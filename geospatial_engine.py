
import numpy as np
import rasterio
import matplotlib.pyplot as plt
import folium

from rasterio.warp import transform_bounds


# ======================================================
# AETHER | ADVANCED GEOSPATIAL INTELLIGENCE ENGINE
# ======================================================

class AETHERGeospatialEngine:

    def __init__(self):
        self.image = None
        self.profile = None
        self.bounds = None
        self.crs = None
        self.transform = None
        self.width = None
        self.height = None
        self.count = None

    # ==================================================
    # 1. LOAD GEOSPATIAL DATA
    # ==================================================

    def load_geospatial_data(self, file_path):

        with rasterio.open(file_path) as src:

            self.image = src.read()
            self.profile = src.profile
            self.bounds = src.bounds
            self.crs = src.crs
            self.transform = src.transform
            self.width = src.width
            self.height = src.height
            self.count = src.count

        return {
            "Width": self.width,
            "Height": self.height,
            "Bands": self.count,
            "CRS": str(self.crs),
            "Bounds": str(self.bounds)
        }

    # ==================================================
    # 2. RASTER METADATA
    # ==================================================

    def get_metadata(self):

        if self.profile is None:
            raise ValueError("Load raster data first.")

        return {
            "Driver": self.profile["driver"],
            "Width": self.width,
            "Height": self.height,
            "Band Count": self.count,
            "Data Type": self.profile["dtype"],
            "CRS": str(self.crs),
            "Transform": str(self.transform)
        }

    # ==================================================
    # 3. SPATIAL DATA SUMMARY
    # ==================================================

    def get_spatial_data_summary(self):

        if self.image is None:
            raise ValueError("Load raster data first.")

        return {
            "Total Pixels": self.width * self.height,
            "Total Bands": self.count,
            "Dimensions": f"{self.width} x {self.height}",
            "Coordinate System": str(self.crs),
            "Spatial Bounds": str(self.bounds)
        }

    # ==================================================
    # 4. BAND STATISTICS
    # ==================================================

    def calculate_band_statistics(self, file_path):

        results = []

        with rasterio.open(file_path) as src:

            for i in range(1, src.count + 1):

                band = src.read(i).astype(float)

                valid = np.isfinite(band)

                if src.nodata is not None:
                    valid &= band != src.nodata

                values = band[valid]

                if values.size == 0:
                    results.append({
                        "Band": i,
                        "Status": "No valid pixels"
                    })
                    continue

                results.append({
                    "Band": i,
                    "Minimum": float(np.min(values)),
                    "Maximum": float(np.max(values)),
                    "Mean": float(np.mean(values)),
                    "Standard Deviation": float(np.std(values)),
                    "Median": float(np.median(values))
                })

        return results

    # ==================================================
    # 5. RASTER QUALITY ASSESSMENT
    # ==================================================

    def assess_raster_quality(self, file_path):

        results = []

        with rasterio.open(file_path) as src:

            for i in range(1, src.count + 1):

                band = src.read(i)

                valid = np.isfinite(band)

                if src.nodata is not None:
                    valid &= band != src.nodata

                total = band.size
                valid_count = int(np.count_nonzero(valid))
                invalid_count = total - valid_count

                percentage = (
                    valid_count / total * 100
                    if total else 0
                )

                results.append({
                    "Band": i,
                    "Total Pixels": int(total),
                    "Valid Pixels": valid_count,
                    "Invalid Pixels": invalid_count,
                    "Valid Percentage": round(percentage, 2),
                    "Quality Status": (
                        "GOOD" if percentage >= 95
                        else "WARNING" if percentage >= 80
                        else "POOR"
                    )
                })

        return results

    # ==================================================
    # 6. SPATIAL VALIDATION
    # ==================================================

    def validate_spatial_data(self):

        checks = [
            {
                "Check": "Raster Loaded",
                "Status": self.image is not None
            },
            {
                "Check": "CRS Available",
                "Status": self.crs is not None
            },
            {
                "Check": "Transform Available",
                "Status": self.transform is not None
            },
            {
                "Check": "Valid Dimensions",
                "Status": (
                    self.width is not None
                    and self.height is not None
                    and self.width > 0
                    and self.height > 0
                )
            },
            {
                "Check": "Bands Available",
                "Status": (
                    self.count is not None
                    and self.count > 0
                )
            }
        ]

        return checks

    # ==================================================
    # 7. SPATIAL ANOMALY DETECTION
    # ==================================================

    def detect_spatial_anomalies(self, file_path):

        anomalies = []

        with rasterio.open(file_path) as src:

            for i in range(1, src.count + 1):

                band = src.read(i).astype(float)

                valid = np.isfinite(band)

                if src.nodata is not None:
                    valid &= band != src.nodata

                values = band[valid]

                if values.size == 0:
                    anomalies.append({
                        "Band": i,
                        "Status": "No valid data"
                    })
                    continue

                mean = np.mean(values)
                std = np.std(values)

                anomaly_count = (
                    int(np.sum(np.abs(values - mean) > 3 * std))
                    if std > 0 else 0
                )

                anomalies.append({
                    "Band": i,
                    "Anomaly Pixels": anomaly_count,
                    "Anomaly Percentage": round(
                        anomaly_count / values.size * 100, 3
                    )
                })

        return anomalies

    # ==================================================
    # 8. SPATIAL RESOLUTION ANALYSIS
    # ==================================================

    def analyze_spatial_resolution(self, file_path):

        with rasterio.open(file_path) as src:

            transform = src.transform

            pixel_width = float(np.hypot(
                transform.a, transform.d
            ))

            pixel_height = float(np.hypot(
                transform.b, transform.e
            ))

            gsd_width = None
            gsd_height = None
            unit = "Unknown"

            if src.crs and src.crs.is_geographic:

                center_lat = (
                    src.bounds.bottom + src.bounds.top
                ) / 2

                gsd_width = pixel_width * 111320 * np.cos(
                    np.radians(center_lat)
                )

                gsd_height = pixel_height * 111320

                unit = "degrees"

            elif src.crs and src.crs.is_projected:

                unit = src.crs.linear_units

                conversion = {
                    "metre": 1.0,
                    "meter": 1.0,
                    "metres": 1.0,
                    "meters": 1.0,
                    "foot": 0.3048,
                    "feet": 0.3048,
                    "US survey foot": 0.3048006096
                }

                factor = conversion.get(unit)

                if factor is not None:

                    gsd_width = pixel_width * factor
                    gsd_height = pixel_height * factor

            if gsd_width is not None and gsd_height is not None:

                average_gsd = (gsd_width + gsd_height) / 2

                if average_gsd < 5:
                    classification = "Very High Resolution"
                elif average_gsd < 10:
                    classification = "High Resolution"
                elif average_gsd < 30:
                    classification = "Medium Resolution"
                else:
                    classification = "Coarse Resolution"

            else:
                average_gsd = None
                classification = "Unknown"

            return {
                "Raster Width": src.width,
                "Raster Height": src.height,
                "Total Pixels": src.width * src.height,
                "Pixel Width": pixel_width,
                "Pixel Height": pixel_height,
                "Resolution Unit": unit,
                "GSD Width (meters)": gsd_width,
                "GSD Height (meters)": gsd_height,
                "Average GSD (meters)": average_gsd,
                "Resolution Classification": classification,
                "CRS": str(src.crs)
            }

    # ==================================================
    # 9. ADVANCED SATELLITE COVERAGE MAPPING
    # ==================================================

    def create_map(self):

        if self.bounds is None:
            raise ValueError("Load geospatial data first.")

        if self.crs is None:
            raise ValueError("Raster CRS is missing.")

        west, south, east, north = transform_bounds(
            self.crs,
            "EPSG:4326",
            self.bounds.left,
            self.bounds.bottom,
            self.bounds.right,
            self.bounds.top,
            densify_pts=21
        )

        if not (
            -180 <= west <= 180
            and -180 <= east <= 180
            and -90 <= south <= 90
            and -90 <= north <= 90
            and west < east
            and south < north
        ):
            raise ValueError("Invalid geographic bounds.")

        center_lat = (south + north) / 2
        center_lon = (west + east) / 2

        geo_map = folium.Map(
            location=[center_lat, center_lon],
            zoom_start=8,
            tiles="OpenStreetMap",
            control_scale=True
        )

        coverage = folium.FeatureGroup(
            name="AETHER Satellite Coverage"
        )

        folium.Rectangle(
            bounds=[
                [south, west],
                [north, east]
            ],
            color="#00BFFF",
            weight=3,
            fill=True,
            fill_color="#00BFFF",
            fill_opacity=0.20,
            tooltip="AETHER Satellite Coverage",
            popup=f"""
            <b>AETHER Satellite Intelligence</b><br>
            CRS: {self.crs}<br>
            West: {west:.6f}<br>
            East: {east:.6f}<br>
            South: {south:.6f}<br>
            North: {north:.6f}
            """
        ).add_to(coverage)

        coverage.add_to(geo_map)

        folium.Marker(
            [center_lat, center_lon],
            tooltip="Satellite Image Center",
            popup="AETHER Geographic Center",
            icon=folium.Icon(
                color="blue",
                icon="globe"
            )
        ).add_to(geo_map)

        folium.LayerControl().add_to(geo_map)

        geo_map.fit_bounds([
            [south, west],
            [north, east]
        ])

        return geo_map

    # ==================================================
    # 10. SATELLITE VISUAL PREVIEW
    # ==================================================

    def get_visual_preview(self, file_path):

        with rasterio.open(file_path) as src:

            band = src.read(1).astype(float)
            nodata = src.nodata

        valid = np.isfinite(band)

        if nodata is not None:
            valid &= band != nodata

        display = np.ma.masked_where(~valid, band)

        fig, ax = plt.subplots(figsize=(12, 8))

        image = ax.imshow(
            display,
            cmap="viridis"
        )

        ax.set_title(
            "AETHER | Satellite Raster Preview",
            fontsize=15
        )

        ax.set_xlabel("Pixel Column")
        ax.set_ylabel("Pixel Row")

        fig.colorbar(
            image,
            ax=ax,
            label="Pixel Value"
        )

        fig.tight_layout()

        return fig
