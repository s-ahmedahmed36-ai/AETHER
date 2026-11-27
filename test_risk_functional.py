from risk_engine import AETHERRiskEngine

tests = [
    {
        "name": "Low Risk Test",
        "water": 90,
        "vegetation": 90,
        "expected_score": 10.0,
        "expected_class": "Low",
    },
    {
        "name": "Moderate Risk Test",
        "water": 50,
        "vegetation": 50,
        "expected_score": 50.0,
        "expected_class": "Moderate",
    },
    {
        "name": "High Risk Test",
        "water": 10,
        "vegetation": 10,
        "expected_score": 90.0,
        "expected_class": "High",
    },
    {
        "name": "Boundary Score 30",
        "water": 100,
        "vegetation": 50,
        "expected_score": 30.0,
        "expected_class": "Moderate",
    },
    {
        "name": "Boundary Score 60",
        "water": 100,
        "vegetation": 0,
        "expected_score": 60.0,
        "expected_class": "High",
    },
]

passed = 0
failed = 0

print("=" * 55)
print("AETHER RISK ENGINE FUNCTIONAL TEST")
print("=" * 55)

for test in tests:

    engine = AETHERRiskEngine()

    water_stats = {
        "Water Coverage (%)": test["water"]
    }

    vegetation_stats = {
        "Vegetation Coverage (%)": test["vegetation"]
    }

    result = engine.assess(
        water_stats,
        vegetation_stats
    )

    score_ok = (
        result["Experimental Risk Score"]
        == test["expected_score"]
    )

    class_ok = (
        result["Risk Classification"]
        == test["expected_class"]
    )

    if score_ok and class_ok:

        passed += 1
        status = "PASS"

    else:

        failed += 1
        status = "FAIL"

    print("\nTest:", test["name"])
    print("Status:", status)
    print("Actual Score:", result["Experimental Risk Score"])
    print("Actual Classification:", result["Risk Classification"])
    print("Expected Score:", test["expected_score"])
    print("Expected Classification:", test["expected_class"])

print("\n" + "=" * 55)
print("FINAL FUNCTIONAL TEST SUMMARY")
print("=" * 55)

print("Total Tests:", len(tests))
print("Passed:", passed)
print("Failed:", failed)

if failed == 0:
    print("RESULT: ALL TESTS PASSED")
else:
    print("RESULT: SOME TESTS FAILED")

print("=" * 55)
