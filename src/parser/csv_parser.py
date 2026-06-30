import pandas as pd
from pathlib import Path


class CSVParser:
    """
    Reads recruiter CSV files and returns a list of dictionaries.
    """

    def __init__(self, csv_path: str):
        self.csv_path = Path(csv_path)

    def parse(self):
        """
        Reads CSV into a list of dictionaries.
        """

        if not self.csv_path.exists():
            raise FileNotFoundError(f"CSV file not found: {self.csv_path}")

        dataframe = pd.read_csv(self.csv_path)

        return dataframe.to_dict(orient="records")