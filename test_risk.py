
from risk_engine import AETHERRiskEngine

water_stats = {
    "Water Coverage (%)": 40
}

vegetation_stats = {
    "Vegetation Coverage (%)": 50
}

engine = AETHERRiskEngine()

results = engine.assess(
    water_stats,
    vegetation_stats
)

print("=" * 45)
print("AETHER ENVIRONMENTAL RISK ASSESSMENT")
print("=" * 45)

for key, value in results.items():
    print(f"{key}: {value}")

print("\nRISK ENGINE TEST: SUCCESS")
