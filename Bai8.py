from pathlib import Path
from datetime import datetime
import pandas as pd
import json

files = Path("log").glob("*.json")
rows = []

for f in files:
    d = datetime.strptime(f.stem.replace("log_", ""), "%Y-%m-%d").date()
    data = json.load(open(f, encoding="utf-8"))
    if isinstance(data, dict):
        data = [data]
    for item in data:
        if isinstance(item, dict):
            item["date"] = d
            rows.append(item)

df = pd.DataFrame(rows)
daily = df.groupby("date")["duration"].sum().reset_index()
daily.to_csv("daily_report.csv", index=False)
