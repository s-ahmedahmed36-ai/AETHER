from unified_engine import AETHERUnifiedEngine

print("=" * 60)
print("AETHER | UNIFIED ENGINE TEST")
print("=" * 60)

engine = AETHERUnifiedEngine()

results = engine.analyze(
    image_path="test_satellite.tif"
)

print("\n[1] UNIFIED ANALYSIS")
print("SUCCESS")

print("\n[2] SUMMARY")

summary = engine.get_summary()

for key, value in summary.items():
    print(f"\n{key}:")
    print(value)

print("\n[3] RESULT COMPONENTS")

for key in results:
    print(f"{key}: AVAILABLE")

print("\n" + "=" * 60)
print("AETHER UNIFIED ENGINE TEST COMPLETED")
print("=" * 60)