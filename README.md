# Laboratory 8: ETL Pipeline Testing

The project source code is in [lab8_etl_testing/](./lab8_etl_testing/).

## Contents
- ETL pipeline and employee sample CSV
- Pytest tests for extraction, transformation, and SQLite loading
- Great Expectations data quality checks
- Runtime and memory performance tests
- Requirements and test runner

## Run
Open the project folder and install dependencies:

```bash
cd lab8_etl_testing
python -m pip install -r requirements.txt
python etl_pipeline.py
python run_all_tests.py
```

The ETL pipeline creates `employees.db` in the project working directory.

## Test evidence
The recorded run has 6 passed, 1 skipped, and 0 failed. The skipped integration test requires Great Expectations, which was unavailable in the test environment. See `evidence/` for the execution log and environment note.
