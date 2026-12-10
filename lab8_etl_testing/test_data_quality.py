from pathlib import Path
import pandas as pd
import pytest
from etl_pipeline import ETLPipeline

ROOT = Path(__file__).resolve().parent
CSV = ROOT / "data" / "raw_data.csv"


def test_data_quality_with_great_expectations(tmp_path):
    ge = pytest.importorskip("great_expectations")
    pipeline = ETLPipeline(db_path=tmp_path / "employees.db")
    pipeline.run_pipeline(CSV)

    dataset = ge.from_pandas(pipeline.transformed_data)
    expected_columns = [
        "id", "name", "age", "salary", "department", "join_date",
        "experience_years", "salary_category"
    ]
    assert dataset.expect_table_columns_to_match_ordered_list(expected_columns).success
    assert dataset.expect_column_values_to_be_unique("id").success
    assert dataset.expect_column_values_to_not_be_null("id").success
    assert dataset.expect_column_values_to_not_be_null("name").success
    assert dataset.expect_column_values_to_not_be_null("salary").success
    assert dataset.expect_column_values_to_be_between("age", 18, 70).success
    assert dataset.expect_column_values_to_be_between("salary", 10000, 200000).success
    assert dataset.expect_column_values_to_be_in_set(
        "department", ["IT", "HR", "Finance"]
    ).success
