
import json
import os
import tempfile

import pandas as pd
import streamlit as st

from src.pipeline import analyze_fasta


st.set_page_config(
    page_title="GeneWeaver | Genomics Intelligence",
    page_icon="🧬",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------- VISUAL DESIGN ----------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=Manrope:wght@400;500;600;700;800&display=swap');

:root {
    --bg: #080d18;
    --panel: #101a2b;
    --panel2: #131f33;
    --line: #24334a;
    --cyan: #43e5d2;
    --violet: #9b8cff;
    --muted: #8ea0b9;
    --white: #edf5ff;
}

html, body, [class*="css"] {
    font-family: 'Manrope', sans-serif;
}

.stApp {
    background:
      radial-gradient(ellipse at 75% 0%, rgba(57, 91, 160, .19), transparent 38%),
      radial-gradient(ellipse at 0% 35%, rgba(39, 193, 180, .08), transparent 35%),
      var(--bg);
    color: var(--white);
}

[data-testid="stHeader"] {
    background: transparent;
}

[data-testid="stSidebar"] {
    background: #0b1321;
    border-right: 1px solid var(--line);
}

[data-testid="stSidebar"] * {
    color: var(--white);
}

.block-container {
    max-width: 1450px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

h1, h2, h3 {
    color: var(--white) !important;
    letter-spacing: -0.04em;
}

p, label, .stMarkdown {
    color: #c4d0e0;
}

.brand {
    font-size: 13px;
    letter-spacing: 3px;
    color: var(--cyan);
    font-weight: 800;
    text-transform: uppercase;
}

.hero {
    position: relative;
    overflow: hidden;
    padding: 34px 38px;
    border: 1px solid #2b4660;
    border-radius: 22px;
    background: linear-gradient(115deg, #14253a 0%, #101b30 56%, #201d43 100%);
    margin-bottom: 25px;
}

.hero:after {
    content: "🧬";
    position: absolute;
    right: 45px;
    top: 18px;
    font-size: 100px;
    opacity: .12;
    transform: rotate(-18deg);
}

.hero h1 {
    font-size: clamp(34px, 4vw, 54px);
    margin: 10px 0 5px 0;
    font-weight: 800;
}

.hero p {
    color: #aebed2;
    max-width: 650px;
    font-size: 15px;
    margin-bottom: 0;
}

.pill {
    display: inline-block;
    border: 1px solid rgba(67,229,210,.35);
    color: var(--cyan);
    background: rgba(67,229,210,.08);
    padding: 6px 12px;
    border-radius: 30px;
    font-size: 11px;
    letter-spacing: 1.4px;
    font-weight: 800;
}

.section-kicker {
    color: var(--cyan);
    font-family: 'DM Mono', monospace;
    letter-spacing: 2px;
    font-size: 11px;
    margin-bottom: 5px;
}

.section-title {
    color: var(--white);
    font-size: 23px;
    font-weight: 800;
    margin-bottom: 15px;
}

.metric-card {
    background: linear-gradient(145deg, #142238, #0e192a);
    border: 1px solid var(--line);
    border-radius: 16px;
    padding: 19px 20px;
    min-height: 112px;
}

.metric-label {
    color: #91a5bf;
    font-size: 11px;
    text-transform: uppercase;
    letter-spacing: 1.5px;
    font-weight: 700;
}

.metric-value {
    color: #f3f8ff;
    font-size: 30px;
    font-weight: 800;
    margin-top: 9px;
}

.metric-note {
    color: var(--cyan);
    font-size: 11px;
    margin-top: 2px;
}

.panel {
    background: rgba(16,26,43,.92);
    border: 1px solid var(--line);
    border-radius: 18px;
    padding: 22px;
    margin: 12px 0;
}

.status {
    padding: 13px 16px;
    border-radius: 12px;
    background: rgba(67,229,210,.07);
    border: 1px solid rgba(67,229,210,.25);
    color: #bceee8;
    font-size: 13px;
}

div.stButton > button {
    background: linear-gradient(100deg, #31cdbd, #7770e8);
    color: #07121d;
    border: 0;
    border-radius: 11px;
    min-height: 48px;
    font-weight: 800;
    letter-spacing: .2px;
    transition: .2s ease;
}

div.stButton > button:hover {
    border: 1px solid #8ff9ed;
    color: white;
    box-shadow: 0 0 22px rgba(67,229,210,.2);
}

.stTextInput input, .stNumberInput input {
    background: #0c1727 !important;
    color: white !important;
    border: 1px solid #30445f !important;
    border-radius: 10px !important;
}

[data-testid="stFileUploader"] {
    background: #0c1727;
    border: 1px dashed #42627c;
    border-radius: 14px;
    padding: 12px;
}

.stSlider [data-baseweb="slider"] {
    color: var(--cyan);
}

[data-testid="stDataFrame"] {
    border: 1px solid var(--line);
    border-radius: 12px;
    overflow: hidden;
}

hr {
    border-color: var(--line);
}

footer {
    visibility: hidden;
}
</style>
""", unsafe_allow_html=True)


# ---------- SIDEBAR ----------
with st.sidebar:
    st.markdown('<div class="brand">🧬 GENEWEAVER</div>', unsafe_allow_html=True)
    st.markdown("### Analysis Console")
    st.caption("GENOMICS • SEQUENCE INTELLIGENCE")
    st.divider()

    st.markdown("**01 / TARGET CONFIGURATION**")
    target = st.text_input(
        "Target DNA sequence",
        value="ATGC",
        help="Use only A, C, G and T.",
    ).strip().upper()

    max_mismatches = st.slider(
        "Mismatch tolerance",
        0, 10, 0,
    )

    st.markdown("**02 / COMPUTE CONFIGURATION**")
    chunk_size = st.number_input(
        "Chunk size",
        min_value=1,
        max_value=1000000,
        value=8,
        step=1,
    )

    st.divider()
    st.markdown("**SYSTEM STATUS**")
    st.markdown(
        '<div class="status">● Application online<br>'
        '● Python pipeline connected<br>'
        '● FASTA analysis enabled</div>',
        unsafe_allow_html=True,
    )
    st.caption("GeneWeaver • Development build")


# ---------- HERO ----------
st.markdown("""
<div class="hero">
    <div class="pill">GENOMICS INTELLIGENCE PLATFORM</div>
    <h1>GeneWeaver</h1>
    <p>
      Precision DNA sequence scanning for CRISPR target-match exploration.
      Upload genomic data, configure mismatch tolerance and inspect
      computational alignment results.
    </p>
</div>
""", unsafe_allow_html=True)

left, right = st.columns([1.35, 1])

with left:
    st.markdown('<div class="section-kicker">01 / DATA INPUT</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-title">Genome workspace</div>', unsafe_allow_html=True)

    uploaded_file = st.file_uploader(
        "Upload a genome file",
        type=["fasta", "fa", "fna", "txt"],
        help="Supported formats: FASTA, FA, FNA and TXT.",
    )

with right:
    st.markdown('<div class="section-kicker">02 / ANALYSIS PROFILE</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-title">Your configuration</div>', unsafe_allow_html=True)

    st.markdown(
        f"""
        <div class="panel">
          <div class="metric-label">TARGET SEQUENCE</div>
          <div style="font-family:'DM Mono';font-size:23px;color:#43e5d2;
                      letter-spacing:4px;margin:8px 0 16px">{target or "NOT SET"}</div>
          <div class="metric-label">MISMATCH TOLERANCE</div>
          <div style="font-size:22px;font-weight:800;margin-top:5px">
              {max_mismatches} <span style="font-size:12px;color:#91a5bf">maximum mismatches</span>
          </div>
          <div style="margin-top:14px;color:#91a5bf;font-size:12px">
              Chunk size: {int(chunk_size):,} bases
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

run_analysis = st.button(
    "▶   EXECUTE SEQUENCE ANALYSIS",
    type="primary",
    use_container_width=True,
)


# ---------- ANALYSIS ENGINE ----------
if run_analysis:
    if uploaded_file is None:
        st.error("Upload a FASTA file to begin analysis.")
    elif not target:
        st.error("Enter a target DNA sequence.")
    else:
        temporary_path = None

        try:
            with tempfile.NamedTemporaryFile(
                mode="wb", suffix=".fasta", delete=False
            ) as temp:
                temp.write(uploaded_file.getvalue())
                temporary_path = temp.name

            with st.spinner("Processing genome data through the alignment pipeline..."):
                report = analyze_fasta(
                    file_path=temporary_path,
                    target=target,
                    chunk_size=int(chunk_size),
                    max_mismatches=max_mismatches,
                )

            st.success("Analysis completed. Results returned by the Python pipeline.")

            total_sequences = len(report["results"])
            total_matches = sum(
                item["match_count"] for item in report["results"].values()
            )
            total_bases = sum(
                item["sequence_length"] for item in report["results"].values()
            )

            st.markdown('<div class="section-kicker">03 / LIVE ANALYSIS OUTPUT</div>', unsafe_allow_html=True)
            st.markdown('<div class="section-title">Genome intelligence overview</div>', unsafe_allow_html=True)

            m1, m2, m3 = st.columns(3)

            metrics = [
                (m1, "SEQUENCES ANALYSED", total_sequences, "FASTA records processed"),
                (m2, "TOTAL BASE PAIRS", f"{total_bases:,}", "DNA bases scanned"),
                (m3, "POTENTIAL MATCHES", total_matches, "Within mismatch threshold"),
            ]

            for col, label, value, note in metrics:
                with col:
                    st.markdown(
                        f"""
                        <div class="metric-card">
                          <div class="metric-label">{label}</div>
                          <div class="metric-value">{value}</div>
                          <div class="metric-note">{note}</div>
                        </div>
                        """,
                        unsafe_allow_html=True,
                    )

            st.markdown("### Compute report")
            if report["gpu_available"]:
                st.warning(
                    "CUDA is available on this machine, but the integrated "
                    "pipeline currently performs alignment on the CPU."
                )
            else:
                st.info(
                    "CPU execution active. CUDA GPU is unavailable in this environment."
                )

            st.caption(f"Pipeline status: {report['processing_mode']}")

            st.divider()
            st.markdown('<div class="section-kicker">04 / MATCH INSPECTION</div>', unsafe_allow_html=True)
            st.markdown('<div class="section-title">Sequence-level results</div>', unsafe_allow_html=True)

            all_rows = []

            for name, result in report["results"].items():
                with st.expander(
                    f"{name}  |  {result['match_count']} potential matches",
                    expanded=True,
                ):
                    a, b, c = st.columns(3)
                    a.metric("Sequence length", f"{result['sequence_length']:,}")
                    b.metric("Chunks", result["chunk_count"])
                    c.metric("Matches", result["match_count"])

                    rows = [
                        {
                            "Sequence": name,
                            "Position (0-based)": match["position"],
                            "Position (1-based)": match["position"] + 1,
                            "Mismatches": match["mismatches"],
                        }
                        for match in result["matches"]
                    ]

                    all_rows.extend(rows)

                    if rows:
                        df = pd.DataFrame(rows)
                        st.dataframe(df, use_container_width=True, hide_index=True)
                        st.markdown("**Mismatch distribution by match position**")
                        st.bar_chart(
                            df.set_index("Position (1-based)")["Mismatches"]
                        )
                    else:
                        st.warning("No matches found at the selected threshold.")

            st.divider()
            st.markdown('<div class="section-kicker">05 / EXPORT</div>', unsafe_allow_html=True)
            st.markdown('<div class="section-title">Download analysis report</div>', unsafe_allow_html=True)

            d1, d2 = st.columns(2)

            with d1:
                st.download_button(
                    "↓  Download JSON report",
                    data=json.dumps(report, indent=4),
                    file_name="geneweaver_report.json",
                    mime="application/json",
                    use_container_width=True,
                )

            with d2:
                if all_rows:
                    csv_data = pd.DataFrame(all_rows).to_csv(index=False)
                    st.download_button(
                        "↓  Download CSV matches",
                        data=csv_data,
                        file_name="geneweaver_matches.csv",
                        mime="text/csv",
                        use_container_width=True,
                    )
                else:
                    st.caption("CSV export becomes available when matches are found.")

        except Exception as error:
            st.error(f"Analysis failed: {error}")

        finally:
            if temporary_path and os.path.exists(temporary_path):
                os.remove(temporary_path)


# ---------- FOOTER ----------
st.markdown("""
<hr>
<div style="display:flex;justify-content:space-between;gap:12px;
            flex-wrap:wrap;color:#8192a9;font-size:11px">
  <span>GENEWEAVER • CRISPR ALIGNMENT ENGINE</span>
  <span>COMPUTATIONAL RESEARCH PROTOTYPE • NOT CLINICAL GUIDANCE</span>
</div>
""", unsafe_allow_html=True)
