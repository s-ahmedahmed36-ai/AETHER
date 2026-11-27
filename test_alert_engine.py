from alert_engine import AETHERAlertEngine

engine = AETHERAlertEngine()

tests = [
    (0, "LOW"),
    (24.9, "LOW"),
    (25, "MODERATE"),
    (49.9, "MODERATE"),
    (50, "HIGH"),
    (74.9, "HIGH"),
    (75, "CRITICAL"),
    (100, "CRITICAL"),
]

for score, expected in tests:
    alert = engine.evaluate_risk(score)
    assert alert["level"] == expected, (
        f"Failed: {score} expected {expected}"
    )
    print(f"PASS | Score: {score} | Level: {alert['level']}")

assert len(engine.get_alert_history()) == len(tests)
assert engine.get_status()["total_alerts"] == len(tests)
assert engine.get_status()["status"] == "ACTIVE"

try:
    engine.evaluate_risk(101)
    raise AssertionError("Invalid score was accepted")
except ValueError:
    print("PASS | Invalid score rejected")

try:
    engine.evaluate_risk(-1)
    raise AssertionError("Negative score was accepted")
except ValueError:
    print("PASS | Negative score rejected")

print("\nALERT ENGINE TEST COMPLETED SUCCESSFULLY")
print(engine.get_status())
