
import numpy as np
import rasterio
import matplotlib.pyplot as plt


class AETHERSatelliteEngine:

    def __init__(self):
        self.image = None
        self.ndvi = None
        self.profile = None

    def load_image(self, file_path):

        with rasterio.open(file_path) as src:

            self.profile = src.profile
            self.image = src.read()

            self.bounds = src.bounds
            self.crs = src.crs
            self.band_count = src.count

        return {
            "bands": self.band_count,
            "width": self.image.shape[2],
            "height": self.image.shape[1],
            "crs": str(self.crs),
            "bounds": str(self.bounds)
        }

    def calculate_ndvi(self, red_band=3, nir_band=4):

        if self.image is None:
            raise ValueError("Load a satellite image first.")

        if red_band == nir_band:
            raise ValueError("Red and NIR bands must differ.")

        if not (
            1 <= red_band <= self.band_count
            and 1 <= nir_band <= self.band_count
        ):
            raise ValueError("Invalid band number.")

        red = self.image[red_band - 1].astype(float)
        nir = self.image[nir_band - 1].astype(float)

        denominator = nir + red

        ndvi = np.full(red.shape, np.nan)

        valid = (
            np.isfinite(red)
            & np.isfinite(nir)
            & (denominator != 0)
        )

        np.divide(
            nir - red,
            denominator,
            out=ndvi,
            where=valid
        )

        self.ndvi = ndvi

        return ndvi

    def get_statistics(self):

        if self.ndvi is None:
            raise ValueError("Calculate NDVI first.")

        valid = self.ndvi[np.isfinite(self.ndvi)]

        if valid.size == 0:
            raise ValueError("No valid NDVI pixels found.")

        return {
            "Mean NDVI": float(np.mean(valid)),
            "Maximum NDVI": float(np.max(valid)),
            "Minimum NDVI": float(np.min(valid)),
            "Vegetation Pixels (%)": float(
                np.mean(valid > 0.3) * 100
            ),
            "Valid Pixels": int(valid.size)
        }

    def plot_ndvi(self):

        if self.ndvi is None:
            raise ValueError("Calculate NDVI first.")

        fig, ax = plt.subplots(figsize=(10, 7))

        image = ax.imshow(
            self.ndvi,
            cmap="RdYlGn",
            vmin=-1,
            vmax=1
        )

        ax.set_title("AETHER Satellite NDVI Analysis")
        ax.set_xlabel("Pixel X")
        ax.set_ylabel("Pixel Y")

        fig.colorbar(
            image,
            ax=ax,
            label="NDVI"
        )

        fig.tight_layout()

        return fig
