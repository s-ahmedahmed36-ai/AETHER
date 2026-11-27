
import rasterio
import matplotlib.pyplot as plt

from geospatial_engine import AETHERGeospatialEngine


# ==========================================
# AETHER GEOSPATIAL ENGINE TEST SUITE
# ==========================================

def run_geospatial_tests():

    engine = AETHERGeospatialEngine()

    file_path = "test_satellite.tif"

    print("\n" + "=" * 60)
    print("AETHER | GEOSPATIAL INTELLIGENCE TEST SUITE")
    print("=" * 60)

    # 1. LOAD GEOSPATIAL DATA

    print("\n[1] LOADING GEOSPATIAL DATA")
    analysis = engine.load_geospatial_data(file_path)
    print("Data loaded successfully!")

    # 2. COVERAGE ANALYSIS

    print("\n[2] COVERAGE ANALYSIS")
    print("-" * 45)

    for key, value in analysis.items():
        print(f"{key}: {value}")

    # 3. RASTER METADATA

    print("\n[3] RASTER METADATA")
    print("-" * 45)

    metadata = engine.get_metadata()

    for key, value in metadata.items():
        print(f"{key}: {value}")

    # 4. SPATIAL DATA SUMMARY

    print("\n[4] SPATIAL DATA SUMMARY")
    print("-" * 45)

    summary = engine.get_spatial_data_summary()

    for key, value in summary.items():
        print(f"{key}: {value}")

    # 5. BAND STATISTICS

    print("\n[5] RASTER BAND STATISTICS")
    print("-" * 45)

    statistics = engine.calculate_band_statistics(file_path)

    for item in statistics:
        print(item)

    # 6. RASTER QUALITY ASSESSMENT

    print("\n[6] RASTER QUALITY ASSESSMENT")
    print("-" * 45)

    quality = engine.assess_raster_quality(file_path)

    for item in quality:
        print(item)

    # 7. SPATIAL VALIDATION

    print("\n[7] SPATIAL VALIDATION")
    print("-" * 45)

    validation = engine.validate_spatial_data()

    for item in validation:
        status = "PASS" if item["Status"] else "FAIL"
        print(f'{item["Check"]}: {status}')

    passed = sum(item["Status"] for item in validation)

    print(f"\nValidation Result: {passed}/{len(validation)}")

    # 8. SPATIAL ANOMALY DETECTION

    print("\n[8] SPATIAL ANOMALY DETECTION")
    print("-" * 45)

    anomalies = engine.detect_spatial_anomalies(file_path)

    for item in anomalies:
        print(item)

    # 9. MAP GENERATION

    print("\n[9] INTERACTIVE MAP GENERATION")
    print("-" * 45)

    geo_map = engine.create_map()
    geo_map.save("aether_geospatial_map.html")

    print("Map saved: aether_geospatial_map.html")

    # 10. VISUAL PREVIEW

    print("\n[10] SATELLITE IMAGE PREVIEW")
    print("-" * 45)

    preview = engine.get_visual_preview(file_path)

    preview.savefig(
        "aether_satellite_preview.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close(preview)

    print("Preview saved: aether_satellite_preview.png")

    # FINAL REPORT

    print("\n" + "=" * 60)
    print("AETHER | FINAL TEST REPORT")
    print("=" * 60)

    print("Geospatial Data Loading: SUCCESS")
    print("Coverage Analysis: SUCCESS")
    print("Raster Metadata: SUCCESS")
    print("Spatial Summary: SUCCESS")
    print("Band Statistics: SUCCESS")
    print("Raster Quality Assessment: SUCCESS")
    print(f"Spatial Validation: {passed}/{len(validation)}")
    print("Anomaly Detection: SUCCESS")
    print("Interactive Map: SUCCESS")
    print("Satellite Preview: SUCCESS")

    print("\nAETHER GEOSPATIAL TESTING COMPLETED!")
    print("=" * 60)


if __name__ == "__main__":
    try:
        run_geospatial_tests()

    except Exception as error:
        print("\n[ERROR] GEOSPATIAL TEST FAILED")
        print(f"Reason: {error}")
        raise

