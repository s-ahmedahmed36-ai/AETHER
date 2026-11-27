

import numpy as np
import rasterio
import matplotlib.pyplot as plt


class AETHERChangeDetection:

    def analyze(self, old_image, new_image):

        with rasterio.open(old_image) as src:
            old_data = src.read().astype(float)

        with rasterio.open(new_image) as src:
            new_data = src.read().astype(float)

        if old_data.shape != new_data.shape:
            raise ValueError(
                "Images must have the same dimensions and bands."
            )

        if old_data.shape[0] < 4:
            raise ValueError("Four spectral bands are required.")

        old_red = old_data[2]
        old_nir = old_data[3]

        new_red = new_data[2]
        new_nir = new_data[3]

        old_ndvi = (
            (old_nir - old_red) /
            (old_nir + old_red + 1e-8)
        )

        new_ndvi = (
            (new_nir - new_red) /
            (new_nir + new_red + 1e-8)
        )

        change = new_ndvi - old_ndvi

        return {
            "old_ndvi": old_ndvi,
            "new_ndvi": new_ndvi,
            "change_map": change,
            "mean_change": float(np.mean(change)),
            "improved_pixels": int(np.sum(change > 0.1)),
            "declined_pixels": int(np.sum(change < -0.1)),
            "stable_pixels": int(np.sum(np.abs(change) <= 0.1))
        }

    def save_map(self, result):

        plt.figure(figsize=(10, 7))

        plt.imshow(
            result["change_map"],
            cmap="RdYlGn",
            vmin=-1,
            vmax=1
        )

        plt.colorbar(label="NDVI Change")

        plt.title("AETHER Environmental Change Detection")

        plt.savefig(
            "aether_change_detection.png",
            dpi=300,
            bbox_inches="tight"
        )

        plt.close()
