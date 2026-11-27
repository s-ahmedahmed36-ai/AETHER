
import numpy as np
import matplotlib.pyplot as plt


class AETHERWaterEngine:

    def __init__(self):
        self.ndwi = None
        self.water_mask = None

    def calculate_ndwi(self, green, nir):

        green = np.asarray(green, dtype=float)
        nir = np.asarray(nir, dtype=float)

        if green.shape != nir.shape:
            raise ValueError("Green and NIR shapes must match.")

        denominator = green + nir

        self.ndwi = np.full(green.shape, np.nan)

        valid = (
            np.isfinite(green)
            & np.isfinite(nir)
            & (denominator != 0)
        )

        np.divide(
            green - nir,
            denominator,
            out=self.ndwi,
            where=valid
        )

        return self.ndwi

    def detect_water(self, threshold=0.0):

        if self.ndwi is None:
            raise ValueError("Calculate NDWI first.")

        self.water_mask = (
            np.isfinite(self.ndwi)
            & (self.ndwi > threshold)
        )

        return self.water_mask

    def get_statistics(self):

        if self.water_mask is None:
            raise ValueError("Run water detection first.")

        valid = np.isfinite(self.ndwi)

        total = np.count_nonzero(valid)
        water = np.count_nonzero(self.water_mask)

        return {
            "Total Valid Pixels": int(total),
            "Water Pixels": int(water),
            "Water Coverage (%)": (
                float(water / total * 100)
                if total else 0.0
            )
        }

    def plot_water_map(self):

        if self.water_mask is None:
            raise ValueError("Run water detection first.")

        fig, ax = plt.subplots(figsize=(10, 7))

        ax.imshow(
            self.water_mask,
            cmap="Blues",
            interpolation="nearest"
        )

        ax.set_title("AETHER Water Detection Map")
        ax.set_xlabel("Pixel X")
        ax.set_ylabel("Pixel Y")

        fig.tight_layout()

        return fig

