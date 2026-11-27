
import numpy as np
import rasterio
from rasterio.transform import from_origin

height = 128
width = 128

np.random.seed(42)

# Synthetic satellite bands:
# Band 1: Blue
# Band 2: Green
# Band 3: Red
# Band 4: Near Infrared (NIR)

red_before = np.full((height, width), 0.20, dtype=np.float32)
nir_before = np.full((height, width), 0.70, dtype=np.float32)
green_before = np.full((height, width), 0.35, dtype=np.float32)
blue_before = np.full((height, width), 0.15, dtype=np.float32)

# Add small synthetic variation
for band in (red_before, nir_before, green_before, blue_before):
    band += np.random.normal(0, 0.01, (height, width)).astype(np.float32)

before = np.stack([
    blue_before,
    green_before,
    red_before,
    nir_before
])

after = before.copy()

# Simulate vegetation decline in a selected region
after[2, 35:85, 40:90] = 0.40
after[3, 35:85, 40:90] = 0.35

# Keep reflectance values within valid range
before = np.clip(before, 0, 1)
after = np.clip(after, 0, 1)

transform = from_origin(30.0, 31.0, 0.0001, 0.0001)

profile = {
    "driver": "GTiff",
    "height": height,
    "width": width,
    "count": 4,
    "dtype": "float32",
    "crs": "EPSG:4326",
    "transform": transform
}

for filename, image in [
    ("before.tif", before),
    ("after.tif", after)
]:
    with rasterio.open(filename, "w", **profile) as dst:
        dst.write(image)

print("AETHER MULTIBAND TEST IMAGES CREATED")
print("Before: 4 bands")
print("After: 4 bands")
print("Synthetic vegetation decline region: 35:85, 40:90")
