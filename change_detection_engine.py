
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

            if not 1 <= red_band <= src.count:
                raise ValueError("Invalid Red band number.")

            if not 1 <= nir_band <= src.count:
                raise ValueError("Invalid NIR band number.")

            if red_band == nir_band:
                raise ValueError("Red and NIR must be different bands.")

            red = src.read(red_band).astype(np.float32)
            nir = src.read(nir_band).astype(np.float32)

            valid = (
                np.isfinite(red)
                & np.isfinite(nir)
                & (src.read_masks(red_band) > 0)
                & (src.read_masks(nir_band) > 0)
            )

            # Apply raster scale and offset metadata.
            red = (
                red * float(src.scales[red_band - 1])
                + float(src.offsets[red_band - 1])
            )

            nir = (
                nir * float(src.scales[nir_band - 1])
                + float(src.offsets[nir_band - 1])
            )

            valid &= np.isfinite(red) & np.isfinite(nir)

            profile = src.profile.copy()

            metadata = {
                "width": src.width,
                "height": src.height,
                "count": src.count,
                "crs": src.crs,
                "transform": src.transform
            }

        return red, nir, valid, profile, metadata

    def calculate_ndvi(self, red, nir, valid):

        denominator = nir + red

        valid = (
            valid
            & np.isfinite(denominator)
            & (np.abs(denominator) > 1e-8)
        )

        ndvi = np.full(red.shape, np.nan, dtype=np.float32)

        with np.errstate(divide="ignore", invalid="ignore"):
            ndvi[valid] = (
                (nir[valid] - red[valid])
                / denominator[valid]
            )

        # NDVI is physically bounded between -1 and +1.
        valid &= (
            np.isfinite(ndvi)
            & (ndvi >= -1.0001)
            & (ndvi <= 1.0001)
        )

        ndvi[~valid] = np.nan

        return ndvi, valid

    def analyze(
        self,
        before_path,
        after_path,
        red_band=3,
        nir_band=4,
        threshold=0.05
    ):

        if not np.isfinite(threshold) or threshold <= 0:
            raise ValueError("Threshold must be a positive finite number.")

        br, bn, bv, bp, bm = self.load_image(
            before_path, red_band, nir_band
        )

        ar, an, av, ap, am = self.load_image(
            after_path, red_band, nir_band
        )

        # Spatial and raster compatibility checks.
        if bm["width"] != am["width"] or bm["height"] != am["height"]:
            raise ValueError("Image dimensions do not match.")

        if bm["count"] != am["count"]:
            raise ValueError("Raster band counts do not match.")

        if bm["crs"] is None or am["crs"] is None:
            raise ValueError("Both images must have a valid CRS.")

        if bm["crs"] != am["crs"]:
            raise ValueError("CRS does not match.")

        if bm["transform"] != am["transform"]:
            raise ValueError("Geographic transforms do not match.")

        self.profile = bp.copy()

        self.before_ndvi, vb = self.calculate_ndvi(br, bn, bv)
        self.after_ndvi, va = self.calculate_ndvi(ar, an, av)

        self.valid_mask = vb & va

        valid_count = int(np.count_nonzero(self.valid_mask))

        if valid_count == 0:
            raise ValueError("No common valid pixels found.")

        self.change_map = np.full(
            br.shape, np.nan, dtype=np.float32
        )

        self.change_map[self.valid_mask] = (
            self.after_ndvi[self.valid_mask]
            - self.before_ndvi[self.valid_mask]
        )

        changes = self.change_map[self.valid_mask]

        increased = int(np.count_nonzero(changes > threshold))
        decreased = int(np.count_nonzero(changes < -threshold))
        stable = int(np.count_nonzero(np.abs(changes) <= threshold))

        total = changes.size

        self.statistics = {
            "Mean NDVI Before": float(
                np.mean(self.before_ndvi[self.valid_mask])
            ),
            "Mean NDVI After": float(
                np.mean(self.after_ndvi[self.valid_mask])
            ),
            "Mean NDVI Change": float(np.mean(changes)),
            "Minimum NDVI Change": float(np.min(changes)),
            "Maximum NDVI Change": float(np.max(changes)),
            "Vegetation Increased (%)": float(increased / total * 100),
            "Vegetation Decreased (%)": float(decreased / total * 100),
            "Stable Areas (%)": float(stable / total * 100),
            "Valid Pixels": int(total),
            "Excluded Pixels": int(changes.size * 0 + br.size - total),
            "Threshold": float(threshold),
            "CRS": str(bm["crs"]),
            "Raster Width": int(bm["width"]),
            "Raster Height": int(bm["height"])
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
