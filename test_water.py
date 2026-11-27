
import numpy as np
from satellite_engine import AETHERSatelliteEngine
from water_engine import AETHERWaterEngine

satellite = AETHERSatelliteEngine()
satellite.load_image("test_satellite.tif")

green = satellite.image[1].astype(float)
nir = satellite.image[3].astype(float)

water = AETHERWaterEngine()
ndwi = water.calculate_ndwi(green, nir)

print("\n===== AETHER WATER DIAGNOSTICS =====")

print("Green Band:")
print("Min:", np.nanmin(green))
print("Max:", np.nanmax(green))
print("Mean:", np.nanmean(green))

print("\nNIR Band:")
print("Min:", np.nanmin(nir))
print("Max:", np.nanmax(nir))
print("Mean:", np.nanmean(nir))

print("\nNDWI:")
print("Min:", np.nanmin(ndwi))
print("Max:", np.nanmax(ndwi))
print("Mean:", np.nanmean(ndwi))

print("\nWater Statistics:")
water.detect_water(threshold=0.0)
print(water.get_statistics())
