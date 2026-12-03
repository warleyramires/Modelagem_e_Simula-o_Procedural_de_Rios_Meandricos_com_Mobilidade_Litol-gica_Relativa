#pragma once

#include "meanders.h"

#include <algorithm>
#include <cmath>
#include <cstdlib>
#include <fstream>
#include <iomanip>
#include <limits>
#include <ostream>
#include <sstream>
#include <string>
#include <vector>

struct BenchmarkMetrics
{
	long long totalTimeNs = 0;
	double timePerStepNs = 0.0;
	double finalSinuosity = 0.0;
	double finalCurvilinearLength = 0.0;
	double finalLinearLength = 0.0;
	double maxLateralDisplacement = 0.0;
	double referenceCenterlineError = -1.0;
	double referenceCenterlineRmse = -1.0;
	double referenceCenterlineP95 = -1.0;
	double referenceCenterlineMaxError = -1.0;
	int finalPointCount = 0;
	int invalidValues = 0;
};

inline bool IsKnownScenario(const std::string& scenario)
{
	return scenario == "plano"
		|| scenario == "litologia_plana"
		|| scenario == "terreno"
		|| scenario == "relevo_litologia"
		|| scenario == "avulsao"
		|| scenario == "rio_real";
}

inline bool HasRealRiverData()
{
	const char* directory = std::getenv("REAL_RIVER_DATA_DIR");
	return directory != nullptr && *directory != '\0';
}

inline std::string RealRiverPath(const std::string& filename)
{
	const char* directory = std::getenv("REAL_RIVER_DATA_DIR");
	if (directory == nullptr || *directory == '\0')
		return std::string();
	return std::string(directory) + "/" + filename;
}

inline ScalarField2D LoadRealPng(const std::string& filename,
	double minimum, double maximum)
{
	int width = 0, height = 0, channels = 0;
	unsigned char* data = stbi_load(filename.c_str(), &width, &height,
		&channels, 1);
	if (data == nullptr || width < 2 || height < 2)
	{
		if (data != nullptr)
			stbi_image_free(data);
		return ScalarField2D();
	}

	ScalarField2D field(width, height, Box2D(Vector2(0.0), 20000.0), 0.0);
	for (int row = 0; row < height; row++)
		for (int col = 0; col < width; col++)
		{
			const int pngRow = (height - 1) - row;
			const double normalized = double(data[pngRow * width + col]) / 255.0;
			field.Set(row, col, minimum + normalized * (maximum - minimum));
		}
	stbi_image_free(data);
	return field;
}

inline std::vector<Vector2> LoadRealCenterline()
{
	std::ifstream input(RealRiverPath("centerline.csv"));
	std::vector<Vector2> points;
	std::string line;
	while (std::getline(input, line))
	{
		if (line.empty() || line[0] == '#')
			continue;
		std::replace(line.begin(), line.end(), ';', ',');
		std::stringstream values(line);
		std::string xText, yText;
		if (!std::getline(values, xText, ',') || !std::getline(values, yText, ','))
			continue;
		try
		{
			points.emplace_back(std::stod(xText), std::stod(yText));
		}
		catch (const std::exception&)
		{
			continue;
		}
	}
	return points;
}

inline std::vector<Vector2> LoadRealReferenceCenterline()
{
	const std::string filename = RealRiverPath("reference_centerline.csv");
	if (filename.empty())
		return std::vector<Vector2>();
	std::ifstream input(filename);
	std::vector<Vector2> points;
	std::string line;
	while (std::getline(input, line))
	{
		if (line.empty() || line[0] == '#')
			continue;
		std::replace(line.begin(), line.end(), ';', ',');
		std::stringstream values(line);
		std::string xText, yText;
		if (!std::getline(values, xText, ',') || !std::getline(values, yText, ','))
			continue;
		try
		{
			points.emplace_back(std::stod(xText), std::stod(yText));
		}
		catch (const std::exception&)
		{
			continue;
		}
	}
	return points;
}

inline std::vector<Vector2> InitialPoints(const std::string& scenario)
{
	if (scenario == "rio_real")
	{
		const std::vector<Vector2> points = LoadRealCenterline();
		if (!points.empty())
			return points;
	}
	if (scenario == "terreno" || scenario == "relevo_litologia")
	{
		return
		{
			Vector2(0, -8500), Vector2(0, -1750), Vector2(0, -1000),
			Vector2(0, 0), Vector2(0, 1000), Vector2(0, 1500), Vector2(0, 8500)
		};
	}
	return
	{
		Vector2(-7500, 0), Vector2(-1750, 0), Vector2(-1000, 0),
		Vector2(0, 0), Vector2(1000, 0), Vector2(1500, 0), Vector2(7500, 0)
	};
}

inline double ChannelWidthForScenario(const std::string& scenario)
{
	// O centroline real é normalizado para um domínio de 20 km. Uma largura
	// menor evita que a rotina de cutoff trate meandros próximos, já presentes
	// no traçado observado, como uma nova avulsão artificial.
	return scenario == "rio_real" ? 5.0 : 50.0;
}

inline ScalarField2D BuildTerrain(const std::string& scenario)
{
	if (scenario == "rio_real")
		return LoadRealPng(RealRiverPath("terrain.png"), 0.0, 2500.0);

	ScalarField2D terrain(256, 256, Box2D(Vector2(0.0), 10000.0), 0.0);
	if (scenario != "terreno" && scenario != "relevo_litologia")
		return terrain;

	const Box2D box = terrain.GetBox();
	for (int i = 0; i < terrain.SizeX(); i++)
	{
		const double x = box[0].x + (box[1].x - box[0].x) * double(i) / 255.0;
		for (int j = 0; j < terrain.SizeY(); j++)
		{
			const double y = box[0].y + (box[1].y - box[0].y) * double(j) / 255.0;
			const double height = 400.0
				+ 250.0 * std::sin(x / 1800.0) * std::cos(y / 2200.0)
				+ (scenario == "relevo_litologia"
					? 120.0 * std::sin((x + y) / 900.0)
					: 0.0);
			terrain.Set(i, j, height);
		}
	}
	return terrain;
}

inline ScalarField2D BuildUniformLithology(const ScalarField2D& terrain)
{
	if (terrain.SizeX() < 2 || terrain.SizeY() < 2)
		return ScalarField2D();
	return ScalarField2D(terrain.SizeX(), terrain.SizeY(), terrain.GetBox(), 1.0);
}

inline ScalarField2D BuildHeterogeneousLithology(
	const ScalarField2D& terrain,
	const std::string& scenario);

inline ScalarField2D BuildLithology(const std::string& scenario,
	const ScalarField2D& terrain)
{
	if (scenario == "rio_real")
		return LoadRealPng(RealRiverPath("lithology.png"), 0.25, 1.75);
	return BuildHeterogeneousLithology(terrain, scenario);
}

inline ScalarField2D BuildHeterogeneousLithology(
	const ScalarField2D& terrain,
	const std::string& scenario = "")
{
	ScalarField2D field(256, 256, terrain.GetBox(), 1.0);
	const Box2D box = field.GetBox();
	if (scenario == "litologia_plana")
	{
		// In ScalarField2D::GetValueBilinear, index j maps to world X and i to world Y.
		// Varying along j places resistant/neutral/erodible zones transversally across the horizontal channel.
		for (int j = 0; j < field.SizeY(); j++)
		{
			const double x = box[0].x + (box[1].x - box[0].x) * double(j) / 255.0;
			const double value = x < -3000.0 ? 0.25 : (x > 3000.0 ? 1.75 : 1.0);
			for (int i = 0; i < field.SizeX(); i++)
				field.Set(i, j, value);
		}
		return field;
	}
	for (int i = 0; i < field.SizeX(); i++)
	{
		const double coord = box[0].y + (box[1].y - box[0].y) * double(i) / 255.0;
		const double value = coord < -3000.0 ? 0.25 : (coord > 3000.0 ? 1.75 : 1.0);
		for (int j = 0; j < field.SizeY(); j++)
			field.Set(i, j, value);
	}
	return field;
}

template<typename Simulation>
inline void RunScenarioSteps(Simulation& simulation, const std::string& scenario, int steps)
{
	if (scenario == "avulsao")
	{
		const int avulsionStep = Math::Clamp(int(0.7 * steps), 1, steps);
		for (int i = 0; i < avulsionStep; i++)
			simulation.Step();
		simulation.TriggerAvulsion();
		simulation.TriggerAvulsion();
		for (int i = avulsionStep; i < steps; i++)
			simulation.Step();
		return;
	}
	simulation.Step(steps);
}

inline double PointToSegmentDistance(const Vector2& p,
	const Vector2& a,
	const Vector2& b)
{
	const Vector2 ab = b - a;
	const Vector2 ap = p - a;
	const double ab2 = ab.x * ab.x + ab.y * ab.y;
	if (ab2 <= 1.0e-18)
		return Magnitude(ap);
	const double t = Math::Clamp((ap.x * ab.x + ap.y * ab.y) / ab2, 0.0, 1.0);
	const Vector2 proj(a.x + t * ab.x, a.y + t * ab.y);
	return Magnitude(p - proj);
}

inline double DistanceToPolyline(const Vector2& p,
	const std::vector<Vector2>& polyline)
{
	double best = std::numeric_limits<double>::infinity();
	for (size_t i = 0; i + 1 < polyline.size(); i++)
	{
		const double d = PointToSegmentDistance(p, polyline[i], polyline[i + 1]);
		if (d < best)
			best = d;
	}
	return best;
}

inline BenchmarkMetrics MeasureChannel(Channel& channel,
	const std::vector<Vector2>& initialPoints,
	const std::vector<Vector2>& referencePoints,
	long long elapsedNs,
	int steps)
{
	BenchmarkMetrics metrics;
	metrics.totalTimeNs = elapsedNs;
	metrics.timePerStepNs = double(elapsedNs) / double(steps);
	metrics.finalSinuosity = channel.Sinuosity();
	metrics.finalCurvilinearLength = channel.CurvilinearLength();
	metrics.finalLinearLength = channel.Length();
	metrics.finalPointCount = channel.Size();
	const int count = Math::Min(channel.Size(), int(initialPoints.size()));
	for (int i = 0; i < count; i++)
		metrics.maxLateralDisplacement = Math::Max(
			metrics.maxLateralDisplacement,
			Magnitude(channel.Point(i) - initialPoints[i]));
	for (int i = 0; i < channel.Size(); i++)
	{
		if (!Math::IsNumber(channel.Point(i).x)
			|| !Math::IsNumber(channel.Point(i).y)
			|| !Math::IsNumber(channel.MigrationRate(i)))
			metrics.invalidValues++;
	}
	if (referencePoints.size() >= 2 && channel.Size() >= 2)
	{
		std::vector<Vector2> simPoints;
		simPoints.reserve(size_t(channel.Size()));
		for (int i = 0; i < channel.Size(); i++)
			simPoints.push_back(channel.Point(i));

		// Eixo longitudinal principal definido pelas extremidades da curva inicial
		// (ou da referência, caso initialPoints seja degenerado), para restringir
		// a distância simétrica à faixa de sobreposição comum e evitar artefatos
		// de truncamento nas bordas de máscaras NDWI.
		const std::vector<Vector2>& axisSource = initialPoints.size() >= 2 ? initialPoints : referencePoints;
		const Vector2 origin = axisSource.front();
		const Vector2 chord = axisSource.back() - axisSource.front();
		const double chordLen = Magnitude(chord);
		const bool useOverlap = chordLen > 1.0e-6;
		const Vector2 axis = useOverlap ? Vector2(chord.x / chordLen, chord.y / chordLen) : Vector2(1.0, 0.0);

		auto project = [&](const Vector2& pt) {
			return (pt.x - origin.x) * axis.x + (pt.y - origin.y) * axis.y;
		};

		double lo = -std::numeric_limits<double>::infinity();
		double hi = std::numeric_limits<double>::infinity();
		if (useOverlap)
		{
			double simMin = std::numeric_limits<double>::infinity();
			double simMax = -std::numeric_limits<double>::infinity();
			for (const Vector2& pt : simPoints)
			{
				const double s = project(pt);
				simMin = Math::Min(simMin, s);
				simMax = Math::Max(simMax, s);
			}
			double refMin = std::numeric_limits<double>::infinity();
			double refMax = -std::numeric_limits<double>::infinity();
			for (const Vector2& pt : referencePoints)
			{
				const double s = project(pt);
				refMin = Math::Min(refMin, s);
				refMax = Math::Max(refMax, s);
			}
			if (Math::Max(simMin, refMin) < Math::Min(simMax, refMax))
			{
				lo = Math::Max(simMin, refMin);
				hi = Math::Min(simMax, refMax);
			}
		}

		std::vector<double> distances;
		distances.reserve(simPoints.size() + referencePoints.size());
		for (const Vector2& pt : simPoints)
		{
			const double s = project(pt);
			if (s >= lo && s <= hi)
				distances.push_back(DistanceToPolyline(pt, referencePoints));
		}
		for (const Vector2& pt : referencePoints)
		{
			const double s = project(pt);
			if (s >= lo && s <= hi)
				distances.push_back(DistanceToPolyline(pt, simPoints));
		}

		if (!distances.empty())
		{
			double sum = 0.0;
			double sumSq = 0.0;
			double maximumError = 0.0;
			for (double d : distances)
			{
				sum += d;
				sumSq += d * d;
				maximumError = Math::Max(maximumError, d);
			}
			std::sort(distances.begin(), distances.end());
			const size_t p95Index = Math::Min(
				distances.size() - 1,
				size_t(std::ceil(0.95 * double(distances.size()))) > 0
					? size_t(std::ceil(0.95 * double(distances.size()))) - 1
					: size_t(0));
			metrics.referenceCenterlineError = sum / double(distances.size());
			metrics.referenceCenterlineRmse = std::sqrt(sumSq / double(distances.size()));
			metrics.referenceCenterlineP95 = distances[p95Index];
			metrics.referenceCenterlineMaxError = maximumError;
		}
	}
	return metrics;
}

inline void WriteCsvHeader(std::ostream& output)
{
	output << "variant,scenario,steps,seed,repeat,total_time_ns,time_per_step_ns,"
		<< "final_sinuosity,final_curvilinear_length,final_linear_length,"
		<< "max_lateral_displacement,reference_centerline_error,"
		<< "reference_centerline_rmse,reference_centerline_p95,"
		<< "reference_centerline_max_error,"
		<< "final_point_count,invalid_values\n";
}

inline void WriteCsvRow(std::ostream& output,
	const std::string& variant,
	const std::string& scenario,
	int steps,
	int seed,
	int repeat,
	const BenchmarkMetrics& metrics)
{
	output << std::setprecision(17)
		<< variant << ',' << scenario << ',' << steps << ',' << seed << ',' << repeat << ','
		<< metrics.totalTimeNs << ',' << metrics.timePerStepNs << ','
		<< metrics.finalSinuosity << ',' << metrics.finalCurvilinearLength << ','
		<< metrics.finalLinearLength << ',' << metrics.maxLateralDisplacement << ','
		<< metrics.referenceCenterlineError << ','
		<< metrics.referenceCenterlineRmse << ','
		<< metrics.referenceCenterlineP95 << ','
		<< metrics.referenceCenterlineMaxError << ','
		<< metrics.finalPointCount << ',' << metrics.invalidValues << '\n';
}
