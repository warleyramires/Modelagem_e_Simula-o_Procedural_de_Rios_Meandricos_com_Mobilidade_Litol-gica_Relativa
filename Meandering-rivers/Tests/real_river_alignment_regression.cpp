#define STB_IMAGE_IMPLEMENTATION
#include "stb_image.h"

#include "benchmark_common.h"

#include <cmath>
#include <cstdlib>
#include <iostream>
#include <string>
#include <vector>

static bool HasFiniteChannel(const Channel& channel)
{
	for (int i = 0; i < channel.Size(); i++)
		if (!Math::IsNumber(channel.Point(i).x)
			|| !Math::IsNumber(channel.Point(i).y)
			|| !Math::IsNumber(channel.MigrationRate(i)))
			return false;
	return true;
}

static bool SameChannel(const Channel& a, const Channel& b, double epsilon)
{
	if (a.Size() != b.Size())
		return false;
	for (int i = 0; i < a.Size(); i++)
		if (Magnitude(a.Point(i) - b.Point(i)) > epsilon)
			return false;
	return true;
}

int main()
{
	if (!HasRealRiverData())
	{
		std::cerr << "REAL_RIVER_DATA_DIR must be set to Resources/real_river\n";
		return 2;
	}

	const ScalarField2D terrain = BuildTerrain("rio_real");
	const ScalarField2D lithology = BuildLithology("rio_real", terrain);
	const std::vector<Vector2> centerline = InitialPoints("rio_real");

	if (terrain.SizeX() < 2 || terrain.SizeY() < 2
		|| lithology.SizeX() != terrain.SizeX()
		|| lithology.SizeY() != terrain.SizeY()
		|| centerline.size() < 4)
	{
		std::cerr << "real river package failed basic dimensions check\n";
		return 1;
	}

	double elevSum = 0.0;
	double lithoSum = 0.0;
	int insideCount = 0;
	for (const Vector2& p : centerline)
	{
		if (!terrain.Inside(p) || !lithology.Inside(p))
		{
			std::cerr << "centerline point outside raster domain: ("
				<< p.x << ", " << p.y << ")\n";
			return 1;
		}
		const double elev = terrain.GetValueBilinear(p);
		const double mob = lithology.GetValueBilinear(p);
		if (!Math::IsNumber(elev) || !Math::IsNumber(mob) || mob < 0.0)
		{
			std::cerr << "invalid sampled value along centerline\n";
			return 1;
		}
		elevSum += elev;
		lithoSum += mob;
		insideCount++;
	}

	const double terrainMean = terrain.Mean();
	const double centerlineElevMean = elevSum / double(insideCount);
	const double lithologyMean = lithology.Mean();
	const double centerlineLithoMean = lithoSum / double(insideCount);

	if (!(centerlineElevMean < terrainMean))
	{
		std::cerr << "alignment check failed: river centerline elevation ("
			<< centerlineElevMean << ") is not below terrain mean (" << terrainMean << ")\n";
		return 1;
	}

	if (!(centerlineLithoMean > lithologyMean))
	{
		std::cerr << "alignment check failed: river centerline mobility ("
			<< centerlineLithoMean << ") is not above domain lithology mean (" << lithologyMean << ")\n";
		return 1;
	}

	const ScalarField2D uniform = BuildUniformLithology(terrain);
	MeanderSimulation neutralSim(1234, terrain, uniform);
	MeanderSimulation lithoSim(1234, terrain, lithology);
	neutralSim.AddChannel(Channel(centerline, 50.0));
	lithoSim.AddChannel(Channel(centerline, 50.0));

	neutralSim.Step(50);
	lithoSim.Step(50);

	Channel neutralChannel = neutralSim.Channels().at(0);
	Channel lithoChannel = lithoSim.Channels().at(0);
	if (!HasFiniteChannel(neutralChannel) || !HasFiniteChannel(lithoChannel))
	{
		std::cerr << "real river simulation produced invalid values\n";
		return 1;
	}

	if (SameChannel(neutralChannel, lithoChannel, 1.0e-6))
	{
		std::cerr << "real river lithology had no measurable effect vs neutral\n";
		return 1;
	}

	std::cout << "real river alignment passed: "
		<< terrain.SizeX() << "x" << terrain.SizeY()
		<< ", pts=" << insideCount
		<< ", elev_river=" << centerlineElevMean << " < elev_domain=" << terrainMean
		<< ", E_river=" << centerlineLithoMean << " > E_domain=" << lithologyMean
		<< ", neutral_sinuosity=" << neutralChannel.Sinuosity()
		<< ", litho_sinuosity=" << lithoChannel.Sinuosity() << "\n";
	return 0;
}
