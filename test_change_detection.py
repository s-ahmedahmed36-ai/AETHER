
from change_detection import AETHERChangeDetection

engine = AETHERChangeDetection()

print("AETHER CHANGE DETECTION TEST")

result = engine.analyze(
    "test_satellite.tif",
    "test_satellite.tif"
)

print("\nAnalysis Results:")
print("Mean Change:", result["mean_change"])
print("Improved Pixels:", result["improved_pixels"])
print("Declined Pixels:", result["declined_pixels"])
print("Stable Pixels:", result["stable_pixels"])

engine.save_map(result)

print("\nChange Detection Map Saved Successfully!")
