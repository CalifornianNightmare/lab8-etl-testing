from pathlib import Path
import time
from etl_pipeline import ETLPipeline

ROOT = Path(__file__).resolve().parent
CSV = ROOT / "data" / "raw_data.csv"


def test_performance(tmp_path):
    pipeline = ETLPipeline(db_path=tmp_path / "employees.db")
    started = time.perf_counter()
    result = pipeline.run_pipeline(CSV)
    elapsed = time.perf_counter() - started
    print(f"ETL execution time: {elapsed:.4f} seconds")
    assert elapsed < 5, f"ETL took too long: {elapsed:.2f} seconds"
    assert len(result) == 7


def test_memory_usage(tmp_path):
    pipeline = ETLPipeline(db_path=tmp_path / "employees.db")
    pipeline.run_pipeline(CSV)
    memory_bytes = pipeline.transformed_data.memory_usage(deep=True).sum()
    print(f"DataFrame memory usage: {memory_bytes} bytes")
    assert memory_bytes < 10000
