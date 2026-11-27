
from water_engine import AETHERWaterEngine
from vegetation_engine import AETHERVegetationEngine


class AETHEREnvironmentalEngine:

    def __init__(self):
        self.water = AETHERWaterEngine()
        self.vegetation = AETHERVegetationEngine()

    def analyze(self, red, green, nir):

        print("\nAETHER ENVIRONMENTAL INTELLIGENCE")
        print("=" * 45)

        # Water analysis
        self.water.calculate_ndwi(green, nir)
        self.water.detect_water(threshold=0.0)

        water_stats = self.water.get_statistics()

        # Vegetation analysis
        self.vegetation.calculate_ndvi(red, nir)
        self.vegetation.detect_vegetation(threshold=0.3)

        vegetation_stats = self.vegetation.get_statistics()

        # Save analysis maps
        water_fig = self.water.plot_water_map()
        water_fig.savefig("aether_integrated_water.png", dpi=300)

        vegetation_fig = self.vegetation.plot_vegetation_map()
        vegetation_fig.savefig(
            "aether_integrated_vegetation.png",
            dpi=300
        )

        results = {
            "Water Intelligence": water_stats,
            "Vegetation Intelligence": vegetation_stats
        }

        print("\nWATER RESULTS:")
        for key, value in water_stats.items():
            print(f"{key}: {value}")

        print("\nVEGETATION RESULTS:")
        for key, value in vegetation_stats.items():
            print(f"{key}: {value}")

        print("\nEnvironmental analysis completed!")

        return results
