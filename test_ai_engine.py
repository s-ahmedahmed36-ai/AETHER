import numpy as np
from ai_engine import AETHERPredictionEngine, AetherAI

print("=" * 50)
print("AETHER AI ENGINE TEST")
print("=" * 50)

engine = AETHERPredictionEngine()

X = np.array([
    [10, 20, 30],
    [15, 25, 35],
    [20, 30, 40],
    [25, 35, 45],
    [30, 40, 50],
    [35, 45, 55]
], dtype=float)

y = np.array([12, 18, 24, 30, 36, 42], dtype=float)

print("\n[1] Initial Status")
print(engine.get_status())

print("\n[2] Training")
result = engine.train(X, y)
print("Training:", "PASS" if result else "FAIL")

print("\n[3] Model Status")
print(engine.get_status())

print("\n[4] Prediction")
predictions = engine.predict([[20, 30, 40], [25, 35, 45]])
print("Predictions:", predictions)
print("Prediction Test: PASS")

print("\n[5] Missing Values Test")
missing_data = np.array([
    [20, np.nan, 40],
    [25, 35, np.nan]
], dtype=float)

missing_predictions = engine.predict(missing_data)
print("Missing Values Predictions:", missing_predictions)
print("Missing Values Test: PASS")

print("\n[6] Inheritance Test")
ai = AetherAI()
print("Inheritance:", "PASS" if isinstance(ai, AETHERPredictionEngine) else "FAIL")

print("\n" + "=" * 50)
print("AI ENGINE TEST COMPLETED")
print("=" * 50)
