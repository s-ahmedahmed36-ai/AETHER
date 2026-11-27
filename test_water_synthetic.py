
import numpy as np
from water_engine import AETHERWaterEngine

print("=" * 45)
print("AETHER SYNTHETIC WATER TEST")
print("=" * 45)

# Create synthetic satellite bands
green = np.zeros((20, 20), dtype=float)
nir = np.zeros((20, 20), dtype=float)

# First 10 rows represent water
green[:10, :] = 0.8
nir[:10, :] = 0.2

# Remaining rows represent land
green[10:, :] = 0.2
nir[10:, :] = 0.8

# Initialize engine
water = AETHERWaterEngine()

# Calculate NDWI
ndwi = water.calculate_ndwi(green, nir)

# Detect water
water.detect_water(threshold=0.0)

# Print results
print("\nNDWI Min:", np.min(ndwi))
print("NDWI Max:", np.max(ndwi))
print("NDWI Mean:", np.mean(ndwi))

print("\nWater Statistics:")
print(water.get_statistics())

# Save map
fig = water.plot_water_map()
fig.savefig("aether_synthetic_water_map.png", dpi=300)

print("\nMap saved successfully!")
print("AETHER SYNTHETIC TEST: SUCCESS")
