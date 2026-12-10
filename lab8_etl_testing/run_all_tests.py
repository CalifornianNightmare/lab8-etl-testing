from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
TEST_FILES = [
    "tests/test_etl.py",
    "test_data_quality.py",
    "test_performance.py",
]


def run_all_tests():
    results = []
    for test_file in TEST_FILES:
        print(f"\nRunning {test_file}...")
        result = subprocess.run(
            [sys.executable, "-m", "pytest", test_file, "-v"],
            cwd=ROOT,
            text=True,
            capture_output=True,
        )
        print(result.stdout)
        if result.stderr:
            print(result.stderr)
        results.append(result.returncode == 0)

    passed = sum(results)
    total = len(results)
    print(f"\nRESULT: {passed}/{total} test groups passed")
    return passed == total


if __name__ == "__main__":
    raise SystemExit(0 if run_all_tests() else 1)
