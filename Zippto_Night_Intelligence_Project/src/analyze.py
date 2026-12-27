from pathlib import Path
import json
import pandas as pd
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
OUT = ROOT / "outputs"
PROC = ROOT / "data" / "processed"
OUT.mkdir(exist_ok=True, parents=True)
PROC.mkdir(exist_ok=True, parents=True)

FILES = ["orders", "customers", "stores", "riders", "experiment_assignment", "cost_rider_by_hour"]
def load_table(stem):
    p = RAW / f"{stem}.csv"
    if not p.exists():
        return None
    return pd.read_csv(p, low_memory=False)

def profile(df, name):
    return {
        "table": name, "rows": int(len(df)), "columns": int(len(df.columns)),
        "column_names": list(map(str, df.columns)),
        "duplicate_rows": int(df.duplicated().sum()),
        "missing_cells": int(df.isna().sum().sum())
    }

def main():
    tables = {n: load_table(n) for n in FILES}
    tables = {k:v for k,v in tables.items() if v is not None}
    profiles = [profile(v,k) for k,v in tables.items()]
    (OUT/"data_profile.json").write_text(json.dumps(profiles, indent=2), encoding="utf-8")
    if "orders" not in tables:
        raise SystemExit("Missing data/raw/orders.csv. Extract the supplied challenge ZIP into data/raw/.")
    orders = tables["orders"].copy()
    orders.columns = [str(c).strip().lower() for c in orders.columns]

    # Detect likely timestamp fields; convert without silently assuming UTC.
    time_candidates = [c for c in orders.columns if any(x in c for x in ("timestamp","created_at","order_time","placed_at"))]
    for c in time_candidates:
        orders[c] = pd.to_datetime(orders[c], errors="coerce", utc=True)

    # Keep raw data intact; export a working copy and schema for review.
    orders.to_csv(PROC/"orders_working.csv", index=False)
    schema = {name: list(df.columns) for name,df in tables.items()}
    (OUT/"schema.json").write_text(json.dumps(schema, indent=2), encoding="utf-8")
    print("Data profiling complete.")
    print(json.dumps(profiles, indent=2))
    print("Next: map exact source columns to the business definitions in questions.md.")
if __name__ == "__main__":
    main()
