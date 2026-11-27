
import numpy as np
import matplotlib.pyplot as plt


class AETHERVegetationEngine:

    def __init__(self):
        self.ndvi = None
        self.vegetation_mask = None

    def calculate_ndvi(self, red_band, nir_band):

        red = np.asarray(red_band, dtype=float)
        nir = np.asarray(nir_band, dtype=float)

        if red.shape != nir.shape:
            raise ValueError("Band dimensions must match")

        denominator = nir + red

        self.ndvi = np.full(red.shape, np.nan)

        np.divide(
            nir - red,
            denominator,
            out=self.ndvi,
            where=np.isfinite(denominator) &
                  (np.abs(denominator) > 1e-10)
        )

        return self.ndvi

    def detect_vegetation(self, threshold=0.3):

        if self.ndvi is None:
            raise ValueError("Calculate NDVI first")

        self.vegetation_mask = (
            np.isfinite(self.ndvi) &
            (self.ndvi >= threshold)
        )

        return self.vegetation_mask

    def get_statistics(self):

        if self.ndvi is None or self.vegetation_mask is None:
            raise ValueError("Run vegetation detection first")

        valid = np.isfinite(self.ndvi)

        total = int(np.sum(valid))
        vegetation = int(np.sum(self.vegetation_mask))

        coverage = (
            vegetation / total * 100
            if total > 0 else 0
        )

        mean_ndvi = (
            float(np.mean(self.ndvi[valid]))
            if total > 0 else 0
        )

        return {
            "Total Valid Pixels": total,
            "Vegetation Pixels": vegetation,
            "Vegetation Coverage (%)": round(coverage, 2),
            "Mean NDVI": round(mean_ndvi, 4)
        }

    def plot_vegetation_map(self):

        if self.ndvi is None:
            raise ValueError("Calculate NDVI first")

        fig, ax = plt.subplots(figsize=(9, 7))

        image = ax.imshow(
            self.ndvi,
            cmap="RdYlGn",
            vmin=-1,
            vmax=1
        )

        ax.set_title("AETHER Vegetation Intelligence - NDVI")

        fig.colorbar(image, ax=ax, label="NDVI")

        ax.set_xlabel("Pixel X")
        ax.set_ylabel("Pixel Y")

        plt.tight_layout()

        return fig
