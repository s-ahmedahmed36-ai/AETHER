
import numpy as np

from environmental_engine import AETHEREnvironmentalEngine

# Create synthetic satellite data
red = np.zeros((20, 20))
green = np.zeros((20, 20))
nir = np.zeros((20, 20))

# Water region
red[:7, :] = 0.2
green[:7, :] = 0.8
nir[:7, :] = 0.2

# Vegetation region
red[7:14, :] = 0.2
green[7:14, :] = 0.2
nir[7:14, :] = 0.8

# Bare land region
red[14:, :] = 0.8
green[14:, :] = 0.1
nir[14:, :] = 0.8

# Run integrated engine
engine = AETHEREnvironmentalEngine()

results = engine.analyze(red, green, nir)

# Verify results
assert results["Water Intelligence"]["Water Pixels"] == 140

assert results["Vegetation Intelligence"]["Vegetation Pixels"] == 140

print("\nALL INTEGRATION TESTS PASSED!")
print("AETHER ENVIRONMENTAL ENGINE: FULL SUCCESS")
