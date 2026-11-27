
from risk_assessment_engine import AETHEREnvironmentalRiskEngine

engine = AETHEREnvironmentalRiskEngine()

test_statistics = {
    "Mean NDVI Before": 0.65,
    "Mean NDVI After": 0.35,
    "Mean NDVI Change": -0.30,
    "Vegetation Decreased (%)": 40.0,
    "Vegetation Increased (%)": 10.0,
    "Stable Areas (%)": 50.0
}

result = engine.assess(test_statistics)

print("=" * 45)
print("AETHER ENVIRONMENTAL RISK INTELLIGENCE")
print("=" * 45)

for key, value in result.items():
    print(f"\n{key}:")
    print(value)

print("\n" + "=" * 45)
print("TEST COMPLETED SUCCESSFULLY")
print("=" * 45)
