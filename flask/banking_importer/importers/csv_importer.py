import csv, requests
from tenacity import retry, stop_after_attempt, wait_fixed
from typing import Iterator, Dict
from banking_importer.importers.base import BaseImporter


class CSVImporter(BaseImporter):

    def __init__(self, url: str):
        self.url = url
        
    @retry(stop=stop_after_attempt(3), wait=wait_fixed(2))
    def _consult_api(self):
        response = requests.get(self.url, stream=True)
        response.raise_for_status()
        return response

    def fetch(self) -> Iterator[Dict]:
        response = self._consult_api()

        lines = (
            line.decode("utf-8")
            for line in response.iter_lines()
            if line
        )
        
        reader = csv.DictReader(lines, delimiter=",")

        for row in reader:
            yield self._normalize(row)

    def _normalize(self, row: Dict) -> Dict:
        print('row:', row)
        return {
            "age": int(row["age"]),
            "job": row["job"],
            "marital": row["marital"],
            "education": row["education"],
            "default": row["default"],
            "housing": row["housing"],
            "loan": row["loan"],
            "contact": row["contact"],
            "month": row["month"],
            "day_of_week": row["day_of_week"],
            "duration": int(row["duration"]),
            "campaign": int(row["campaign"]),
            "pdays": int(row["pdays"]),
            "previous": int(row["previous"]),
            "poutcome": row["poutcome"],

            # 🔴 CORREÇÃO AQUI
            "emp_var_rate": float(row["emp_var_rate"]),
            "cons_price_idx": float(row["cons_price_idx"]),
            "cons_conf_idx": float(row["cons_conf_idx"]),
            "euribor3m": float(row["euribor3m"]),
            "nr_employed": float(row["nr_employed"]),

            "y": row["y"] == "yes" or row["y"] == "1",
        }
