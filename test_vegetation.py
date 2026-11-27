
import numpy as np

from vegetation_engine import AETHERVegetationEngine

print("=" * 45)
print("AETHER VEGETATION INTELLIGENCE TEST")
print("=" * 45)

# Synthetic satellite data
red = np.zeros((20, 20))
nir = np.zeros((20, 20))

# Vegetation area
red[:10, :] = 0.2
nir[:10, :] = 0.8

# Bare land area
red[10:, :] = 0.8
nir[10:, :] = 0.2

engine = AETHERVegetationEngine()

ndvi = engine.calculate_ndvi(red, nir)

engine.detect_vegetation(threshold=0.3)

print("\nNDVI:")
print("Minimum:", np.nanmin(ndvi))
print("Maximum:", np.nanmax(ndvi))
print("Mean:", np.nanmean(ndvi))

print("\nVegetation Statistics:")

for key, value in engine.get_statistics().items():
    print(f"{key}: {value}")

fig = engine.plot_vegetation_map()

fig.savefig(
    "aether_vegetation_map.png",
    dpi=300
)

print("\nMap saved: aether_vegetation_map.png")
print("\nAETHER VEGETATION ENGINE: FULL TEST SUCCESS")
