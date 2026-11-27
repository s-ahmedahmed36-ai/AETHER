import numpy as np
import rasterio
from rasterio.transform import from_origin

np.random.seed(42)

size = 256

old = np.random.uniform(100, 200, (size, size)).astype(np.float32)
new = old.copy()

# Simulated area of change
new[80:140, 100:170] += 50

transform = from_origin(31.0, 30.5, 0.001, 0.001)

for name, data in [
    ("demo_old.tif", old),
    ("demo_new.tif", new)
]:
    with rasterio.open(
        name,
        "w",
        driver="GTiff",
        width=size,
        height=size,
        count=1,
        dtype="float32",
        crs="EPSG:4326",
        transform=transform
    ) as dst:
        dst.write(data, 1)

print("Demo satellite test images created.")
