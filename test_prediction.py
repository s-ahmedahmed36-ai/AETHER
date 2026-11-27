import numpy as np
from ai_engine import AETHERPredictionEngine


engine = AETHERPredictionEngine()

# Sample environmental data
X = np.array([
    [25, 60, 100],
    [30, 55, 120],
    [20, 70, 80],
    [35, 45, 150],
    [28, 65, 110],
    [22, 75, 90]
], dtype=float)

y = np.array([10, 15, 8, 20, 12, 9], dtype=float)

# Training
print("Training:", engine.train(X, y))

# Status
print("Status:", engine.get_status())

# Prediction
predictions = engine.predict([
    [27, 62, 105],
    [32, 50, 130]
])

print("Predictions:", predictions)

# Missing value test
missing_data = np.array([
    [27, np.nan, 105]
])

print("Missing Data Prediction:", engine.predict(missing_data))

print("\nAI ENGINE TEST: SUCCESS")