from pathlib import Path
import json
import pandas as pd
import streamlit as st
import plotly.express as px

ROOT = Path(__file__).resolve().parent
OUT = ROOT/"outputs"
st.set_page_config(page_title="Zippto Night Intelligence", page_icon="🌙", layout="wide")
st.title("🌙 Zippto Night Intelligence")
st.caption("Night-order profitability, operational performance, and experiment intelligence")

profile_path = OUT/"data_profile.json"
if not profile_path.exists():
    st.warning("Analysis outputs are not available yet. Add the challenge CSV/JSON files to data/raw/ and run `python src/analyze.py`.")
    st.stop()

profiles = json.loads(profile_path.read_text(encoding="utf-8"))
c1,c2,c3 = st.columns(3)
c1.metric("Source tables profiled", len(profiles))
c2.metric("Total source rows", f"{sum(x['rows'] for x in profiles):,}")
c3.metric("Duplicate rows flagged", f"{sum(x['duplicate_rows'] for x in profiles):,}")

st.subheader("Data readiness")
st.dataframe(pd.DataFrame([{
    "Table":x["table"],"Rows":x["rows"],"Columns":x["columns"],
    "Duplicate rows":x["duplicate_rows"],"Missing cells":x["missing_cells"]
} for x in profiles]), use_container_width=True)

schema_path = OUT/"schema.json"
if schema_path.exists():
    with st.expander("Inspect detected source columns"):
        schema = json.loads(schema_path.read_text(encoding="utf-8"))
        for table, cols in schema.items():
            st.markdown(f"**{table}**")
            st.write(", ".join(cols))

st.info("Business KPI cards and charts will populate after the source-column mapping and validated calculations are completed. No placeholder figures are presented as real results.")
