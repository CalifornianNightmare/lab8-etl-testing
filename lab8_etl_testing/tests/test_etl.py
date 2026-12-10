from pathlib import Path
import sqlite3
import pandas as pd
import pytest
from etl_pipeline import ETLPipeline

ROOT = Path(__file__).resolve().parents[1]
CSV = ROOT / "data" / "raw_data.csv"


@pytest.fixture
def pipeline(tmp_path):
    return ETLPipeline(db_path=tmp_path / "employees.db")


def test_extract(pipeline):
    data = pipeline.extract(CSV)
    assert data is not None
    assert len(data) == 7
    assert list(data.columns) == [
        "id", "name", "age", "salary", "department", "join_date"
    ]


def test_transform(pipeline):
    pipeline.extract(CSV)
    data = pipeline.transform()
    assert {"experience_years", "salary_category"}.issubset(data.columns)
    assert all(name == name.strip() for name in data["name"])
    assert set(data["salary_category"]).issubset({"Низкая", "Средняя", "Высокая"})
    assert data.loc[data["id"] == 1, "experience_years"].iloc[0] == 4


def test_load(pipeline):
    pipeline.run_pipeline(CSV)
    with sqlite3.connect(pipeline.db_path) as conn:
        data = pd.read_sql("SELECT * FROM employees", conn)
    assert len(data) == 7
    assert "experience_years" in data.columns


def test_data_quality(pipeline):
    pipeline.extract(CSV)
    data = pipeline.transform()
    assert data["id"].notna().all()
    assert data["name"].notna().all()
    assert data["salary"].notna().all()
    assert (data["salary"] > 0).all()
    assert data["age"].between(18, 70).all()
