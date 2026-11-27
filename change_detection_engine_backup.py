
import numpy as np
import rasterio
import matplotlib.pyplot as plt


class AETHERChangeDetection:

    def __init__(self):
        self.before_ndvi = None
        self.after_ndvi = None
        self.change_map = None
        self.valid_mask = None
        self.statistics = {}
        self.profile = None

    def load_image(self, image_path, red_band=3, nir_band=4):

        with rasterio.open(image_path) as src:

            if src.count < max(red_band, nir_band):
                raise ValueError("Required bands are missing.")

            red = src.read(red_band).astype(np.float32)
            nir = src.read(nir_band).astype(np.float32)

            valid = np.isfinite(red) & np.isfinite(nir)

            if src.nodata is not None:
                valid &= (src.read_masks(red_band) > 0)
                valid &= (src.read_masks(nir_band) > 0)

            profile = src.profile.copy()

        return red, nir, valid, profile

    def calculate_ndvi(self, red, nir, valid):

        denominator = nir + red

        valid = valid & (np.abs(denominator) > 1e-8)

        ndvi = np.full(red.shape, np.nan, dtype=np.float32)

        ndvi[valid] = (
            (nir[valid] - red[valid]) /
            denominator[valid]
        )

        return ndvi, valid

    def analyze(
        self,
        before_path,
        after_path,
        red_band=3,
        nir_band=4,
        threshold=0.05
    ):

        br, bn, bv, bp = self.load_image(
            before_path, red_band, nir_band
        )

        ar, an, av, ap = self.load_image(
            after_path, red_band, nir_band
        )

        if br.shape != ar.shape:
            raise ValueError("Image dimensions do not match.")

        if bp["crs"] != ap["crs"]:
            raise ValueError("CRS does not match.")

        if bp["transform"] != ap["transform"]:
            raise ValueError("Geographic transforms do not match.")

        self.profile = bp.copy()

        self.before_ndvi, vb = self.calculate_ndvi(br, bn, bv)
        self.after_ndvi, va = self.calculate_ndvi(ar, an, av)

        self.valid_mask = vb & va

        self.change_map = np.full(
            br.shape, np.nan, dtype=np.float32
        )

        self.change_map[self.valid_mask] = (
            self.after_ndvi[self.valid_mask] -
            self.before_ndvi[self.valid_mask]
        )

        changes = self.change_map[self.valid_mask]

        if changes.size == 0:
            raise ValueError("No valid pixels found.")

        increased = np.sum(changes > threshold)
        decreased = np.sum(changes < -threshold)
        stable = np.sum(np.abs(changes) <= threshold)

        total = changes.size

        self.statistics = {
            "Mean NDVI Before": float(np.mean(
                self.before_ndvi[self.valid_mask]
            )),
            "Mean NDVI After": float(np.mean(
                self.after_ndvi[self.valid_mask]
            )),
            "Mean NDVI Change": float(np.mean(changes)),
            "Vegetation Increased (%)": float(increased / total * 100),
            "Vegetation Decreased (%)": float(decreased / total * 100),
            "Stable Areas (%)": float(stable / total * 100),
            "Valid Pixels": int(total),
            "CRS": str(bp["crs"]),
            "Raster Width": int(bp["width"]),
            "Raster Height": int(bp["height"])
        }

        return {
            "before_ndvi": self.before_ndvi,
            "after_ndvi": self.after_ndvi,
            "change_map": self.change_map,
            "statistics": self.statistics
        }

    def export_change_geotiff(self, output_path):

        if self.change_map is None or self.profile is None:
            raise ValueError("Run analysis before exporting.")

        profile = self.profile.copy()

        profile.update(
            driver="GTiff",
            count=1,
            dtype="float32",
            nodata=-9999.0,
            compress="deflate",
            tiled=False,
            photometric="MINISBLACK",
            predictor=3
        )

        profile.pop("blockxsize", None)
        profile.pop("blockysize", None)

        output = np.where(
            self.valid_mask,
            self.change_map,
            -9999.0
        ).astype(np.float32)

        with rasterio.open(output_path, "w", **profile) as dst:

            dst.write(output, 1)

            dst.set_band_description(
                1,
                "NDVI Change (After - Before)"
            )

            dst.update_tags(
                PROJECT="AETHER",
                ANALYSIS="Satellite Change Detection",
                INDEX="NDVI",
                METHOD="NDVI Difference"
            )

        return output_path

    def plot_change_map(self):

        if self.change_map is None:
            raise ValueError("Run analysis first.")

        fig, ax = plt.subplots(figsize=(10, 7))

        image = ax.imshow(
            self.change_map,
            cmap="RdYlGn",
            vmin=-1,
            vmax=1
        )

        ax.set_title("AETHER | Environmental Change Detection")

        ax.set_xlabel("Columns")
        ax.set_ylabel("Rows")

        fig.colorbar(
            image,
            ax=ax,
            label="NDVI Change"
        )

        fig.tight_layout()

        return fig
