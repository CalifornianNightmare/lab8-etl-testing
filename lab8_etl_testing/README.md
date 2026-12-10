# Laboratory 8: ETL Pipeline Testing

## Requirements
Python 3.9 or newer is recommended. Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## Run the ETL
From this directory:

```bash
python etl_pipeline.py
```

The command reads `data/raw_data.csv` and creates `employees.db` with an
`employees` table.

## Run all tests

```bash
python run_all_tests.py
```

The test suite covers extraction, transformation, SQLite loading, data quality,
Great Expectations checks, execution time, and DataFrame memory use.

## Project structure
- `data/raw_data.csv`: source employee records.
- `etl_pipeline.py`: Extract, Transform, Load implementation.
- `tests/test_etl.py`: basic pipeline tests.
- `test_data_quality.py`: Great Expectations validation.
- `test_performance.py`: runtime and memory checks.
- `run_all_tests.py`: sequential test runner.

## Notes
The assignment's transformation example calculates experience relative to 2024.
That reference year is retained so the expected results match the supplied
laboratory instructions.
