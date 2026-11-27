
from satellite_engine import AETHERSatelliteEngine
from water_engine import AETHERWaterEngine
from vegetation_engine import AETHERVegetationEngine
from change_detection_engine import AETHERChangeDetection
from risk_assessment_engine import AETHEREnvironmentalRiskEngine

print("=" * 55)
print("AETHER | FULL SYSTEM INTEGRATION TEST")
print("=" * 55)

# Test satellite engine
satellite = AETHERSatelliteEngine()
info = satellite.load_image("test_satellite.tif")

ndvi = satellite.calculate_ndvi(3, 4)
satellite_stats = satellite.get_statistics()

print("\n[1] SATELLITE ENGINE: PASSED")
print(satellite_stats)

# Test vegetation engine
vegetation = AETHERVegetationEngine()
vegetation.calculate_ndvi(
    satellite.image[2],
    satellite.image[3]
)
vegetation.detect_vegetation()

vegetation_stats = vegetation.get_statistics()

print("\n[2] VEGETATION ENGINE: PASSED")
print(vegetation_stats)

# Test water engine
water = AETHERWaterEngine()
water.calculate_ndwi(
    satellite.image[1],
    satellite.image[3]
)
water.detect_water()

water_stats = water.get_statistics()

print("\n[3] WATER ENGINE: PASSED")
print(water_stats)

# Test change detection engine
change = AETHERChangeDetection()

change_results = change.analyze(
    "test_satellite.tif",
    "test_satellite.tif"
)

change_stats = change_results["statistics"]

print("\n[4] CHANGE DETECTION: PASSED")
print(change_stats)

# Test risk engine
risk = AETHEREnvironmentalRiskEngine()

risk_input = {
    "Mean NDVI After": change_stats["Mean NDVI After"],
    "Mean NDVI Change": change_stats["Mean NDVI Change"],
    "Vegetation Decreased (%)": change_stats["Vegetation Decreased (%)"]
}

risk_results = risk.assess(risk_input)

print("\n[5] RISK ASSESSMENT: PASSED")
print(risk_results)

print("\n" + "=" * 55)
print("AETHER INTEGRATION TEST COMPLETED")
print("=" * 55)
