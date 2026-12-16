"""Interactive Streamlit Financial Document Analyzer & PDF Risk/KPI Extractor."""

from __future__ import annotations

import io
import re
from pathlib import Path

import pandas as pd
import streamlit as st
from pypdf import PdfReader

ROOT = Path(__file__).resolve().parent
SAMPLE_PDF = ROOT / "TSLA-Q2-2025-Update.pdf"

st.set_page_config(
    page_title="Financial Document Analyzer",
    page_icon="📑",
    layout="wide",
)


@st.cache_data
def extract_pdf_pages(pdf_bytes: bytes) -> list[dict[str, object]]:
    reader = PdfReader(io.BytesIO(pdf_bytes))
    pages = []
    for idx, page in enumerate(reader.pages, start=1):
        txt = page.extract_text() or ""
        pages.append({"page": idx, "chars": len(txt), "text": txt})
    return pages


def extract_financial_signals(pages: list[dict[str, object]]) -> pd.DataFrame:
    rows = []
    pattern = re.compile(
        r"(Revenue|Gross profit|Operating income|Net income|Free cash flow|Cash and investments|Deliveries|Margin)",
        re.IGNORECASE,
    )
    money_re = re.compile(r"(\$?\d[\d,]*(?:\.\d+)?\s*(?:B|M|billion|million|%)?)", re.IGNORECASE)
    for p in pages:
        for line in str(p["text"]).splitlines():
            if pattern.search(line):
                nums = money_re.findall(line)
                if nums:
                    rows.append(
                        {
                            "Page": p["page"],
                            "Statement_Line": line.strip()[:140],
                            "Detected_Figures": ", ".join(nums[:5]),
                        }
                    )
    return pd.DataFrame(rows).drop_duplicates().head(120)


st.title("Financial Document Analyzer — Structured PDF Audit & Q&A")
st.caption("Upload any quarterly earnings PDF (or inspect bundled Tesla Q2 2025 Update) for structured keyword & figure extraction.")

uploaded = st.sidebar.file_uploader("Upload Financial PDF", type=["pdf"])
if uploaded is not None:
    pdf_bytes = uploaded.getvalue()
    doc_label = uploaded.name
elif SAMPLE_PDF.exists():
    pdf_bytes = SAMPLE_PDF.read_bytes()
    doc_label = SAMPLE_PDF.name
else:
    pdf_bytes = b""
    doc_label = "None"

if pdf_bytes:
    pages = extract_pdf_pages(pdf_bytes)
    signals = extract_financial_signals(pages)

    k1, k2, k3 = st.columns(3)
    k1.metric("Active Document", doc_label[:28])
    k2.metric("Pages Parsed", f"{len(pages)}")
    k3.metric("Financial Line Signals", f"{len(signals)}")

    t1, t2 = st.tabs(["1. Extracted Financial Signals", "2. Keyword Search & Page Inspector"])
    with t1:
        st.dataframe(signals, use_container_width=True, hide_index=True)
        if not signals.empty:
            st.download_button(
                "Export Extracted Financial Signals (CSV)",
                data=signals.to_csv(index=False).encode("utf-8"),
                file_name="financial_signals_extracted.csv",
                mime="text/csv",
            )
    with t2:
        q = st.text_input("Search inside filing", value="Free cash flow")
        hits = [p for p in pages if q.lower() in str(p["text"]).lower()] if q.strip() else pages[:3]
        st.caption(f"Matched {len(hits)} page(s)")
        for h in hits[:8]:
            with st.expander(f"Page {h['page']} ({h['chars']:,} chars)"):
                st.text(str(h["text"])[:4000])
else:
    st.info("Upload a financial PDF in the sidebar to begin analysis.")
