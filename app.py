import streamlit as st
from utils.analyzer import analyze_text

st.set_page_config(
    page_title="Misinformation Risk Analyzer",
    page_icon="🕵️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ---------------- CUSTOM CSS (technical/dashboard look) ----------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;500;700&family=Inter:wght@400;500;600;700&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

code, .mono {
    font-family: 'JetBrains Mono', monospace;
}

.main {
    background-color: #0e1117;
}

/* Header bar */
.header-bar {
    background: linear-gradient(90deg, #1a1d24 0%, #0e1117 100%);
    border: 1px solid #2d3139;
    border-radius: 8px;
    padding: 20px 24px;
    margin-bottom: 24px;
}
.header-title {
    font-family: 'JetBrains Mono', monospace;
    font-size: 1.4rem;
    color: #00d9a3;
    font-weight: 700;
    letter-spacing: -0.5px;
}
.header-sub {
    color: #8b92a3;
    font-size: 0.85rem;
    margin-top: 4px;
}

/* Metric cards */
.metric-card {
    background: #1a1d24;
    border: 1px solid #2d3139;
    border-radius: 8px;
    padding: 18px 20px;
    text-align: left;
}
.metric-label {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.7rem;
    color: #6b7280;
    text-transform: uppercase;
    letter-spacing: 1px;
    margin-bottom: 6px;
}
.metric-value {
    font-family: 'JetBrains Mono', monospace;
    font-size: 2.2rem;
    font-weight: 700;
}

/* Section headers */
.section-header {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.85rem;
    color: #00d9a3;
    text-transform: uppercase;
    letter-spacing: 1.5px;
    border-bottom: 1px solid #2d3139;
    padding-bottom: 8px;
    margin: 24px 0 16px 0;
}

/* Tag chips */
.chip {
    display: inline-block;
    background: #2d1f1f;
    color: #ff6b6b;
    border: 1px solid #4a2c2c;
    border-radius: 4px;
    padding: 4px 10px;
    margin: 4px 4px 4px 0;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.78rem;
}

.chip-claim {
    background: #1f2433;
    color: #6ab0ff;
    border: 1px solid #2c3a4a;
}

/* Technique card */
.tech-card {
    background: #1a1d24;
    border-left: 3px solid #ff9500;
    border-radius: 4px;
    padding: 12px 16px;
    margin-bottom: 10px;
}
.tech-name {
    font-family: 'JetBrains Mono', monospace;
    color: #ff9500;
    font-weight: 600;
    font-size: 0.9rem;
}
.tech-desc {
    color: #c4c9d4;
    font-size: 0.85rem;
    margin-top: 4px;
}

/* Verdict badge */
.verdict-badge {
    display: inline-block;
    padding: 6px 16px;
    border-radius: 4px;
    font-family: 'JetBrains Mono', monospace;
    font-weight: 700;
    font-size: 0.95rem;
    letter-spacing: 0.5px;
}

textarea {
    font-family: 'JetBrains Mono', monospace !important;
}
</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ----------------
st.markdown("""
<div class="header-bar">
    <div class="header-title">&gt; MISINFO_ANALYZER<span style="color:#6b7280;">.v1</span></div>
    <div class="header-sub">NLP-based propaganda &amp; manipulation pattern detection engine — powered by Gemini</div>
</div>
""", unsafe_allow_html=True)

# ---------------- INPUT ----------------
col_input, col_meta = st.columns([3, 1])

with col_input:
    text_input = st.text_area(
        "INPUT_TEXT",
        height=180,
        placeholder="$ paste article / social post / forwarded message here...",
        label_visibility="collapsed"
    )

with col_meta:
    st.markdown('<div class="metric-label">STATUS</div>', unsafe_allow_html=True)
    char_count = len(text_input)
    st.markdown(f'<div class="mono" style="color:#8b92a3; font-size:0.85rem;">chars: {char_count}<br>model: gemini-2.5-flash<br>mode: structured-json</div>', unsafe_allow_html=True)

analyze_btn = st.button("▶ RUN ANALYSIS", type="primary", use_container_width=False)

# ---------------- RESULTS ----------------
if analyze_btn:
    if not text_input.strip():
        st.warning("⚠️ INPUT_TEXT is empty. Paste text first.")
    else:
        with st.spinner("Running inference..."):
            result = analyze_text(text_input)

        if "error" in result:
            st.error("❌ PARSE_ERROR — could not decode model output")
            st.code(result.get("raw_response", ""))
        else:
            risk_score = result.get("risk_score", 0)
            verdict = result.get("verdict", "Unknown")
            em = result.get("emotional_manipulation", {})
            fc = result.get("fact_checkability", {})
            techniques = result.get("propaganda_techniques", [])

            verdict_colors = {
                "Low Risk": ("#0a3d2e", "#00d9a3"),
                "Moderate Risk": ("#3d3a0a", "#e8d44d"),
                "High Risk": ("#3d2a0a", "#ff9500"),
                "Very High Risk": ("#3d0a0a", "#ff6b6b"),
            }
            bg, fg = verdict_colors.get(verdict, ("#1a1d24", "#8b92a3"))

            # ---- TOP METRICS ROW ----
            m1, m2, m3, m4 = st.columns(4)
            with m1:
                st.markdown(f'''
                <div class="metric-card">
                    <div class="metric-label">RISK_SCORE</div>
                    <div class="metric-value" style="color:{fg};">{risk_score}</div>
                </div>''', unsafe_allow_html=True)
            with m2:
                st.markdown(f'''
                <div class="metric-card">
                    <div class="metric-label">VERDICT</div>
                    <div style="margin-top:8px;"><span class="verdict-badge" style="background:{bg}; color:{fg};">{verdict.upper()}</span></div>
                </div>''', unsafe_allow_html=True)
            with m3:
                st.markdown(f'''
                <div class="metric-card">
                    <div class="metric-label">EMOTIONAL_MANIPULATION</div>
                    <div class="metric-value" style="color:#ff6b6b; font-size:1.8rem;">{em.get("score",0)}<span style="font-size:1rem; color:#6b7280;">/100</span></div>
                </div>''', unsafe_allow_html=True)
            with m4:
                st.markdown(f'''
                <div class="metric-card">
                    <div class="metric-label">FACT_CHECKABILITY_RISK</div>
                    <div class="metric-value" style="color:#6ab0ff; font-size:1.8rem;">{fc.get("score",0)}<span style="font-size:1rem; color:#6b7280;">/100</span></div>
                </div>''', unsafe_allow_html=True)

            st.progress(risk_score / 100)

            # ---- SUMMARY ----
            st.markdown('<div class="section-header">// SUMMARY</div>', unsafe_allow_html=True)
            st.markdown(f'<div style="color:#c4c9d4; line-height:1.6;">{result.get("overall_summary","")}</div>', unsafe_allow_html=True)

            # ---- DETAIL COLUMNS ----
            col_a, col_b = st.columns(2)

            with col_a:
                st.markdown('<div class="section-header">// EMOTIONAL_TRIGGERS</div>', unsafe_allow_html=True)
                st.markdown(f'<div style="color:#c4c9d4; font-size:0.88rem; margin-bottom:8px;">{em.get("explanation","")}</div>', unsafe_allow_html=True)
                chips = "".join([f'<span class="chip">{t}</span>' for t in em.get("triggers_found", [])])
                st.markdown(chips if chips else '<span style="color:#6b7280;">none detected</span>', unsafe_allow_html=True)

            with col_b:
                st.markdown('<div class="section-header">// VAGUE_CLAIMS</div>', unsafe_allow_html=True)
                st.markdown(f'<div style="color:#c4c9d4; font-size:0.88rem; margin-bottom:8px;">{fc.get("explanation","")}</div>', unsafe_allow_html=True)
                chips2 = "".join([f'<span class="chip chip-claim">{v}</span>' for v in fc.get("vague_claims", [])])
                st.markdown(chips2 if chips2 else '<span style="color:#6b7280;">none detected</span>', unsafe_allow_html=True)

            # ---- TECHNIQUES ----
            st.markdown('<div class="section-header">// PROPAGANDA_TECHNIQUES_DETECTED</div>', unsafe_allow_html=True)
            if techniques:
                for t in techniques:
                    st.markdown(f'''
                    <div class="tech-card">
                        <div class="tech-name">⚑ {t.get("technique","Unknown").upper()}</div>
                        <div class="tech-desc">{t.get("explanation","")}</div>
                    </div>''', unsafe_allow_html=True)
            else:
                st.markdown('<span style="color:#6b7280;">none detected</span>', unsafe_allow_html=True)

            # ---- RAW JSON ----
            with st.expander("🔬 RAW_JSON_OUTPUT"):
                st.json(result)

st.markdown('<div style="margin-top:40px; color:#4b5160; font-size:0.75rem; font-family:JetBrains Mono;">⚠ AI-generated analysis for educational purposes — not a substitute for professional fact-checking.</div>', unsafe_allow_html=True)