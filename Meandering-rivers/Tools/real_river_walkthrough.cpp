#include <chrono>
#include <cstdlib>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <string>
#include <vector>

#define STB_IMAGE_IMPLEMENTATION
#include "stb_image.h"
#include "../Benchmarks/benchmark_common.h"

namespace
{
struct Diagnostic
{
	int pointIndex = -1;
	Vector2 point = Vector2(0.0);
	Vector2 normal = Vector2(0.0);
	Vector2 query = Vector2(0.0);
	double curvature = 0.0;
	double halfWidth = 0.0;
	double mean = 0.0;
	double value = 0.0;
	double ratio = 1.0;
	double mobility = 1.0;
	double baseRate = 0.0;
	double finalRate = 0.0;
	double corners[4] = { 0.0, 0.0, 0.0, 0.0 };
	double localU = 0.0;
	double localV = 0.0;
	bool valid = false;
};

void Number(std::ostream& out, double value)
{
	if (!Math::IsNumber(value)) out << "null";
	else out << std::setprecision(17) << value;
}

void Vector(std::ostream& out, const Vector2& p)
{
	out << '['; Number(out, p.x); out << ','; Number(out, p.y); out << ']';
}

void Points(std::ostream& out, const std::vector<Vector2>& points)
{
	out << '[';
	for (int i = 0; i < int(points.size()); ++i)
	{
		if (i) out << ',';
		Vector(out, points[i]);
	}
	out << ']';
}

Diagnostic Sample(Channel channel, const ScalarField2D& lithology)
{
	Diagnostic result;
	if (channel.Size() < 5 || lithology.SizeX() < 2 || lithology.SizeY() < 2)
		return result;

	channel.ComputeMigrationRates();
	result.mean = lithology.Mean();
	result.halfWidth = 0.5 * channel.Width();
	for (int i = 1; i < channel.Size() - 1; ++i)
	{
		const Vector2 point = channel.Point(i);
		const Vector2 normal = Normalize(channel.Tangent(i).Orthogonal());
		const double curvature = channel.Curvature(i);
		Vector2 offset(0.0);
		if (curvature > 1.0e-12) offset = -normal * result.halfWidth;
		else if (curvature < -1.0e-12) offset = normal * result.halfWidth;
		else continue;

		const Vector2 query = point + offset;
		if (!lithology.Inside(query)) continue;
		const Vector2 lo = lithology.GetBox()[0];
		const Vector2 hi = lithology.GetBox()[1];
		const double u = (query.x - lo.x) / (hi.x - lo.x);
		const double v = (query.y - lo.y) / (hi.y - lo.y);
		const int j = int(u * (lithology.SizeX() - 1));
		const int k = int(v * (lithology.SizeY() - 1));
		if (j < 0 || k < 0 || j + 1 >= lithology.SizeX() || k + 1 >= lithology.SizeY()) continue;

		const double localU = u * (lithology.SizeX() - 1) - j;
		const double localV = v * (lithology.SizeY() - 1) - k;
		const double e1 = lithology.Get(k, j);
		const double e2 = lithology.Get(k + 1, j);
		const double e4 = lithology.Get(k, j + 1);
		const double e3 = lithology.Get(k + 1, j + 1);
		const double selected = (1.0 - localU) * (1.0 - localV) * e1
			+ (1.0 - localU) * localV * e2
			+ localU * (1.0 - localV) * e4
			+ localU * localV * e3;

		result.pointIndex = i;
		result.point = point;
		result.normal = normal;
		result.query = query;
		result.curvature = curvature;
		result.value = selected;
		result.ratio = selected / result.mean;
		result.mobility = Math::Clamp(result.ratio, 0.25, 2.0);
		result.baseRate = channel.MigrationRate(i);
		result.finalRate = result.baseRate * result.mobility;
		result.corners[0] = e1;
		result.corners[1] = e2;
		result.corners[2] = e4;
		result.corners[3] = e3;
		result.localU = localU;
		result.localV = localV;
		result.valid = true;
		return result;
	}
	return result;
}

void DiagnosticJson(std::ostream& out, const Diagnostic& d)
{
	out << "{\"valid\":" << (d.valid ? "true" : "false")
		<< ",\"point_index\":" << d.pointIndex << ",\"point\":"; Vector(out, d.point);
	out << ",\"normal\":"; Vector(out, d.normal);
	out << ",\"query\":"; Vector(out, d.query);
	out << ",\"curvature\":"; Number(out, d.curvature);
	out << ",\"half_width\":"; Number(out, d.halfWidth);
	out << ",\"mean\":"; Number(out, d.mean);
	out << ",\"value\":"; Number(out, d.value);
	out << ",\"ratio\":"; Number(out, d.ratio);
	out << ",\"mobility\":"; Number(out, d.mobility);
	out << ",\"base_rate\":"; Number(out, d.baseRate);
	out << ",\"final_rate\":"; Number(out, d.finalRate);
	out << ",\"local_u\":"; Number(out, d.localU);
	out << ",\"local_v\":"; Number(out, d.localV);
	out << ",\"corners\":[";
	for (int i = 0; i < 4; ++i) { if (i) out << ','; Number(out, d.corners[i]); }
	out << "]}";
}

void SnapshotJson(std::ostream& out, int step, Channel channel,
	const std::vector<Vector2>& initial, long long elapsedNs)
{
	double displacement = 0.0;
	int invalid = 0;
	for (int i = 0; i < channel.Size(); ++i)
	{
		if (!Math::IsNumber(channel.Point(i).x) || !Math::IsNumber(channel.Point(i).y)) ++invalid;
		if (i < int(initial.size()))
			displacement = Math::Max(displacement, Magnitude(channel.Point(i) - initial[i]));
	}
	out << "{\"step\":" << step << ",\"elapsed_ns\":" << elapsedNs << ",\"points\":"; Points(out, channel.Points());
	out << ",\"point_count\":" << channel.Size() << ",\"sinuosity\":"; Number(out, channel.Sinuosity());
	out << ",\"curvilinear_length\":"; Number(out, channel.CurvilinearLength());
	out << ",\"linear_length\":"; Number(out, channel.Length());
	out << ",\"max_lateral_displacement\":"; Number(out, displacement);
	out << ",\"invalid_values\":" << invalid << '}';
}

void RunJson(std::ostream& out, const std::string& variant, const ScalarField2D& terrain,
	const ScalarField2D& lithology, const std::vector<Vector2>& initial)
{
	const ScalarField2D field = variant == "modificado_litologico"
		? lithology : BuildUniformLithology(terrain);
	MeanderSimulation simulation(1234, terrain, field);
	simulation.AddChannel(Channel(initial, 5.0));
	const std::vector<Vector2> initialPoints = simulation.Channels().at(0).Points();
	const Diagnostic diagnostic = Sample(simulation.Channels().at(0), lithology);
	out << "{\"variant\":\"" << variant << "\",\"seed\":1234,\"steps\":500,\"snapshots\":[";
	SnapshotJson(out, 0, simulation.Channels().at(0), initialPoints, 0);
	const auto begin = std::chrono::steady_clock::now();
	for (int step = 100; step <= 500; step += 100)
	{
		simulation.Step(100);
		out << ',';
		const auto now = std::chrono::steady_clock::now();
		const long long elapsed = std::chrono::duration_cast<std::chrono::nanoseconds>(now - begin).count();
		SnapshotJson(out, step, simulation.Channels().at(0), initialPoints, elapsed);
	}
	out << "],\"diagnostic\":";
	DiagnosticJson(out, diagnostic);
	out << '}';
}
}

int main(int argc, char** argv)
{
	if (argc != 3)
	{
		std::cerr << "uso: real_river_walkthrough <dados> <saida.json>\\n";
		return 2;
	}
	if (setenv("REAL_RIVER_DATA_DIR", argv[1], 1) != 0) return 3;
	const ScalarField2D terrain = BuildTerrain("rio_real");
	const ScalarField2D lithology = BuildLithology("rio_real", terrain);
	const std::vector<Vector2> initial = LoadRealCenterline();
	if (terrain.SizeX() < 2 || lithology.SizeX() < 2 || initial.size() < 4) return 4;
	std::ofstream out(argv[2]);
	if (!out) return 5;
	out << "{\"river\":\"Rio São Francisco — trecho Juazeiro/Petrolina\",\"domain_size\":20000,\"pixel_size\":100";
	out << ",\"terrain_dimensions\":[" << terrain.SizeX() << ',' << terrain.SizeY() << ']';
	out << ",\"lithology_dimensions\":[" << lithology.SizeX() << ',' << lithology.SizeY() << ']';
	out << ",\"terrain_min\":"; Number(out, terrain.Min());
	out << ",\"terrain_max\":"; Number(out, terrain.Max());
	out << ",\"lithology_min\":"; Number(out, lithology.Min());
	out << ",\"lithology_max\":"; Number(out, lithology.Max());
	out << ",\"lithology_mean\":"; Number(out, lithology.Mean());
	out << ",\"variants\":[";
	RunJson(out, "modificado_neutro", terrain, lithology, initial);
	out << ',';
	RunJson(out, "modificado_litologico", terrain, lithology, initial);
	out << "]}\n";
	return 0;
}
