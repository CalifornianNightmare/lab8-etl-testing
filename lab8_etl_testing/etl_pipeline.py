from pathlib import Path
import sqlite3
import pandas as pd


class ETLPipeline:
    def __init__(self, db_path="employees.db"):
        self.raw_data = None
        self.transformed_data = None
        self.db_path = str(db_path)

    def extract(self, file_path):
        """Extract records from a CSV file."""
        path = Path(file_path)
        if not path.exists():
            raise FileNotFoundError(f"Input CSV not found: {path}")
        self.raw_data = pd.read_csv(path)
        return self.raw_data

    def transform(self):
        """Add derived fields and normalize employee names."""
        if self.raw_data is None:
            raise RuntimeError("Call extract() before transform().")

        required = {"id", "name", "age", "salary", "department", "join_date"}
        missing = required.difference(self.raw_data.columns)
        if missing:
            raise ValueError(f"Missing required columns: {sorted(missing)}")

        data = self.raw_data.copy()
        join_dates = pd.to_datetime(data["join_date"], errors="raise")
        data["experience_years"] = 2024 - join_dates.dt.year

        def salary_category(salary):
            if salary < 50000:
                return "Низкая"
            if salary < 60000:
                return "Средняя"
            return "Высокая"

        data["salary_category"] = data["salary"].apply(salary_category)
        data["name"] = data["name"].astype("string").str.strip()
        self.transformed_data = data
        return data

    def load(self, db_path=None):
        """Load transformed records into SQLite."""
        if self.transformed_data is None:
            raise RuntimeError("Call transform() before load().")

        target = str(db_path or self.db_path)
        with sqlite3.connect(target) as conn:
            self.transformed_data.to_sql("employees", conn, if_exists="replace", index=False)
        return target

    def run_pipeline(self, input_file, db_path=None):
        self.extract(input_file)
        self.transform()
        self.load(db_path)
        return self.transformed_data


if __name__ == "__main__":
    root = Path(__file__).resolve().parent
    pipeline = ETLPipeline()
    result = pipeline.run_pipeline(root / "data" / "raw_data.csv")
    print(f"ETL завершен: {len(result)} записей загружено в {pipeline.db_path}")
