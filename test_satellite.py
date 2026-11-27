import numpy as np
import rasterio

from rasterio.transform import from_origin
from satellite_engine import AETHERSatelliteEngine

# Create a small synthetic 4-band GeoTIFF for testing
red = np.full((20, 20), 0.2, dtype=np.float32)
nir = np.full((20, 20), 0.6, dtype=np.float32)

data = np.stack([
    np.full((20, 20), 0.1, dtype=np.float32),
    np.full((20, 20), 0.15, dtype=np.float32),
    red,
    nir
])

with rasterio.open(
    "test_satellite.tif",
    "w",
    driver="GTiff",
    height=20,
    width=20,
    count=4,
    dtype="float32",
    crs="EPSG:4326",
    transform=from_origin(31, 31, 0.01, 0.01)
) as dst:
    dst.write(data)

engine = AETHERSatelliteEngine()

info = engine.load_image("test_satellite.tif")

ndvi = engine.calculate_ndvi(
    red_band=3,
    nir_band=4
)

print("AETHER SATELLITE ENGINE")
print("Image Information:", info)
print("NDVI Statistics:", engine.get_statistics())

engine.plot_ndvi()

import matplotlib.pyplot as plt
plt.show()

print("SATELLITE ENGINE READY")