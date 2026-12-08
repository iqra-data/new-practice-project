import json
from pathlib import Path
import tempfile
import pandas as pd
import streamlit as st
from main import load_audits, summarize
from live_scan import scan

st.set_page_config(page_title="SEO Intelligence", layout="wide")
st.title("SEO Intelligence & Website Monitoring")
st.caption("Local dashboard • historical audit imports and single-page checks")
uploaded = st.file_uploader("Upload audit CSV", type="csv")
try:
    if uploaded:
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "audit.csv"
            path.write_bytes(uploaded.getvalue())
            report = summarize(load_audits(path))
    else:
        report = summarize(load_audits(Path(__file__).with_name("sample_audits.csv")))
        st.info("Showing synthetic example data.")
    if report:
        site = st.selectbox("Website", list(report))
        item = report[site]
        cols = st.columns(3)
        for col, key, label in zip(cols, ["health_score", "broken_links", "lcp_ms"], ["Health score", "Broken links", "LCP (ms)"]):
            delta = item["changes"][key] if item["changes"] else None
            col.metric(label, item["latest"][key], delta, delta_color="normal" if key=="health_score" else "inverse")
        history = pd.DataFrame(item["history"]).set_index("date")
        st.line_chart(history[["health_score"]])
        st.line_chart(history[["broken_links", "missing_titles", "missing_descriptions"]])
        st.line_chart(history[["lcp_ms"]])
        st.write("Regressions:", item["regressions"])
        st.dataframe(history)
        st.download_button("Export report", json.dumps(report, indent=2), "seo-report.json", "application/json")
    else:
        st.warning("No audit rows.")
except (ValueError, KeyError, OSError) as exc:
    st.error(str(exc))
st.divider()
st.subheader("Live single-page HTML audit")
st.caption("Use locally on websites you are authorized to audit. Fetch duration is not LCP. Redirects are not followed.")
url = st.text_input("Website URL", placeholder="https://example.com")
if st.button("Scan page"):
    try:
        st.json(scan(url))
    except Exception as exc:
        st.error(f"Scan failed: {exc}")
