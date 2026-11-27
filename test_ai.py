import numpy as np
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.model_selection import train_test_split

from ai_engine import AETHERPredictionEngine


# Synthetic environmental dataset
X = np.array([
    [60, 10, 400],
    [55, 12, 410],
    [50, 8, 420],
    [48, 9, 430],
    [40, 11, 450],
    [35, 7, 460],
    [65, 13, 405],
    [58, 10, 415],
    [45, 8, 440],
    [42, 12, 445],
    [70, 9, 390],
    [62, 11, 400],
    [38, 6, 470],
    [33, 7, 480],
    [75, 14, 385],
    [30, 5, 490],
    [52, 10, 425],
    [57, 12, 415],
    [41, 8, 455],
    [68, 13, 395]
], dtype=float)

# Target: temperature
y = np.array([
    20, 22, 25, 27, 30,
    32, 24, 26, 28, 29,
    21, 23, 31, 33, 19,
    35, 27, 25, 30, 22
], dtype=float)


# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.25,
    random_state=42
)


# Initialize and train
engine = AETHERPredictionEngine()

engine.train(X_train, y_train)

# Evaluate
predictions = engine.predict(X_test)

mae = mean_absolute_error(y_test, predictions)
r2 = r2_score(y_test, predictions)

print("\n===== AETHER AI ENGINE =====")
print("Training:", engine.get_status())
print("MAE:", round(mae, 3))
print("R2:", round(r2, 3))

# New prediction
new_data = np.array([
    [55, 10, 420]
], dtype=float)

prediction = engine.predict(new_data)

print("Predicted Temperature:", round(float(prediction[0]), 2))
print("============================")