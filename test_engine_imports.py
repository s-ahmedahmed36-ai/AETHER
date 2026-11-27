import subprocess
import sys
import time

MODULES = [
    "ai_engine",
    "alert_engine",
    "change_detection_engine",
    "environmental_engine",
    "geospatial_engine",
    "integration_engine",
    "risk_assessment_engine",
    "risk_engine",
    "satellite_engine",
    "unified_engine",
    "vegetation_engine",
    "water_engine",
    "report_generator",
]

results = []

print("=" * 60)
print("AETHER ENGINE IMPORT AUDIT")
print("=" * 60)

for module in MODULES:
    print(f"\nTesting: {module}")

    command = [
        sys.executable,
        "-c",
        f"import {module}; print('IMPORT_OK')"
    ]

    try:
        start = time.time()

        process = subprocess.run(
            command,
            capture_output=True,
            text=True,
            timeout=20
        )

        elapsed = round(time.time() - start, 2)

        if process.returncode == 0 and "IMPORT_OK" in process.stdout:
            status = "PASS"
            error = ""
        else:
            status = "FAIL"
            error = process.stderr.strip() or process.stdout.strip()

    except subprocess.TimeoutExpired:
        status = "TIMEOUT"
        error = "Import exceeded 20 seconds."
        elapsed = 20

    results.append({
        "module": module,
        "status": status,
        "seconds": elapsed,
        "error": error
    })

    print("Status:", status)
    print("Time:", elapsed, "seconds")

    if error:
        print("Error:", error[:1000])

print("\n" + "=" * 60)
print("FINAL IMPORT SUMMARY")
print("=" * 60)

passed = sum(r["status"] == "PASS" for r in results)
failed = sum(r["status"] == "FAIL" for r in results)
timeouts = sum(r["status"] == "TIMEOUT" for r in results)

print("Total Modules:", len(results))
print("Passed:", passed)
print("Failed:", failed)
print("Timeouts:", timeouts)

print("\nDETAILED RESULTS")

for result in results:
    print(
        result["module"],
        "|",
        result["status"],
        "|",
        result["seconds"],
        "seconds"
    )

print("\nAUDIT COMPLETED")
