from geospatial_engine import AETHERGeospatialEngine

engine = AETHERGeospatialEngine()

engine.load_geospatial_data("test_satellite.tif")

print("\n" + "=" * 55)
print("AETHER | SPATIAL DATA SUMMARY")
print("=" * 55)

summary = engine.get_spatial_data_summary()
# SPATIAL RESOLUTION ANALYSIS

print("\n[NEW] SPATIAL RESOLUTION ANALYSIS")
print("-" * 45)

resolution = engine.analyze_spatial_resolution(file_path)

for key, value in resolution.items():
    print(f"{key}: {value}")

for key, value in summary.items():
    print(f"{key}: {value}")

print("\n" + "=" * 55)
print("AETHER | SPATIAL VALIDATION")
print("=" * 55)

checks = engine.validate_spatial_data()

for check in checks:
    status = "PASS" if check["Status"] else "FAIL"
    print(f'{check["Check"]}: {status}')

print("\nGeospatial testing completed!")