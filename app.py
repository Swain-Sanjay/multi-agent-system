import streamlit as st
import time
import sys
import os
from io import StringIO

# ── Page config ────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="ResearchMind · AI Research Engine",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ── Custom CSS ─────────────────────────────────────────────────────────────────
st.markdown("""
<style>
  @import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Mono:wght@300;400;500&display=swap');

  /* ── Reset & base ── */
  html, body, [class*="css"] { font-family: 'DM Mono', monospace; }

  .stApp {
    background: #0a0a0f;
    color: #e8e4d9;
  }

  /* Hide default streamlit chrome */
  #MainMenu, footer, header { visibility: hidden; }
  .block-container { padding: 2rem 3rem; max-width: 1200px; }

  /* ── Hero header ── */
  .hero {
    text-align: center;
    padding: 3.5rem 0 2rem;
    position: relative;
  }
  .hero::before {
    content: '';
    position: absolute;
    top: 0; left: 50%;
    transform: translateX(-50%);
    width: 600px; height: 300px;
    background: radial-gradient(ellipse at center, rgba(255,200,80,0.08) 0%, transparent 70%);
    pointer-events: none;
  }
  .hero-label {
    font-family: 'DM Mono', monospace;
    font-size: 0.65rem;
    letter-spacing: 0.35em;
    color: #f0a500;
    text-transform: uppercase;
    margin-bottom: 1rem;
  }
  .hero-title {
    font-family: 'Syne', sans-serif;
    font-size: clamp(2.8rem, 6vw, 4.5rem);
    font-weight: 800;
    line-height: 1.0;
    color: #f5f0e8;
    letter-spacing: -0.03em;
    margin: 0 0 1rem;
  }
  .hero-title span { color: #f0a500; }
  .hero-sub {
    font-size: 0.8rem;
    color: #6b6660;
    letter-spacing: 0.05em;
    margin-bottom: 0;
  }

  /* ── Input section ── */
  .input-wrapper {
    background: #111118;
    border: 1px solid #1e1e2a;
    border-radius: 4px;
    padding: 2rem;
    margin: 2rem 0;
  }
  .input-label {
    font-family: 'DM Mono', monospace;
    font-size: 0.65rem;
    letter-spacing: 0.3em;
    color: #f0a500;
    text-transform: uppercase;
    margin-bottom: 0.75rem;
  }

  /* Override streamlit text input */
  .stTextInput > div > div > input {
    background: #0d0d12 !important;
    border: 1px solid #2a2a38 !important;
    border-radius: 2px !important;
    color: #e8e4d9 !important;
    font-family: 'DM Mono', monospace !important;
    font-size: 1.05rem !important;
    padding: 0.9rem 1.2rem !important;
    letter-spacing: 0.02em;
  }
  .stTextInput > div > div > input:focus {
    border-color: #f0a500 !important;
    box-shadow: 0 0 0 1px rgba(240,165,0,0.25) !important;
  }
  .stTextInput > div > div > input::placeholder { color: #3a3a48 !important; }

  /* ── Buttons ── */
  .stButton > button {
    background: #f0a500 !important;
    color: #0a0a0f !important;
    border: none !important;
    border-radius: 2px !important;
    font-family: 'Syne', sans-serif !important;
    font-weight: 700 !important;
    font-size: 0.8rem !important;
    letter-spacing: 0.15em !important;
    text-transform: uppercase !important;
    padding: 0.75rem 2.5rem !important;
    transition: all 0.2s ease !important;
    cursor: pointer !important;
  }
  .stButton > button:hover {
    background: #ffc233 !important;
    transform: translateY(-1px) !important;
    box-shadow: 0 6px 20px rgba(240,165,0,0.3) !important;
  }
  .stButton > button:active { transform: translateY(0) !important; }

  /* ── Step cards ── */
  .step-card {
    background: #111118;
    border: 1px solid #1e1e2a;
    border-left: 3px solid #2a2a38;
    border-radius: 2px;
    padding: 1.25rem 1.5rem;
    margin: 0.6rem 0;
    position: relative;
    transition: border-left-color 0.3s ease;
  }
  .step-card.active { border-left-color: #f0a500; }
  .step-card.done   { border-left-color: #4caf50; }

  .step-header {
    display: flex;
    align-items: center;
    gap: 0.75rem;
    margin-bottom: 0.25rem;
  }
  .step-num {
    font-family: 'DM Mono', monospace;
    font-size: 0.6rem;
    letter-spacing: 0.2em;
    color: #f0a500;
  }
  .step-name {
    font-family: 'Syne', sans-serif;
    font-weight: 700;
    font-size: 0.85rem;
    color: #e8e4d9;
    letter-spacing: 0.04em;
  }
  .step-desc {
    font-size: 0.7rem;
    color: #4a4a58;
    letter-spacing: 0.03em;
    margin-top: 0.2rem;
  }
  .step-icon { font-size: 1rem; }

  /* ── Result panels ── */
  .result-panel {
    background: #0d0d12;
    border: 1px solid #1e1e2a;
    border-radius: 3px;
    padding: 0;
    margin: 1.2rem 0;
    overflow: hidden;
  }
  .result-header {
    background: #111118;
    border-bottom: 1px solid #1e1e2a;
    padding: 0.8rem 1.25rem;
    display: flex;
    align-items: center;
    gap: 0.6rem;
  }
  .result-tag {
    font-family: 'DM Mono', monospace;
    font-size: 0.6rem;
    letter-spacing: 0.25em;
    color: #f0a500;
    text-transform: uppercase;
    background: rgba(240,165,0,0.1);
    padding: 0.2rem 0.6rem;
    border-radius: 1px;
  }
  .result-body {
    padding: 1.25rem;
    font-size: 0.78rem;
    line-height: 1.75;
    color: #c8c4b9;
    letter-spacing: 0.01em;
    white-space: pre-wrap;
    word-break: break-word;
    max-height: 320px;
    overflow-y: auto;
  }

  /* ── Final report ── */
  .report-panel {
    background: #0d0d12;
    border: 1px solid #2a2a20;
    border-top: 3px solid #f0a500;
    border-radius: 3px;
    overflow: hidden;
    margin: 1.5rem 0;
  }
  .report-header {
    background: #111110;
    border-bottom: 1px solid #1e1e10;
    padding: 1rem 1.5rem;
    display: flex;
    align-items: center;
    justify-content: space-between;
  }
  .report-title {
    font-family: 'Syne', sans-serif;
    font-weight: 800;
    font-size: 0.9rem;
    color: #f0a500;
    letter-spacing: 0.08em;
    text-transform: uppercase;
  }
  .report-body {
    padding: 1.75rem;
    font-size: 0.82rem;
    line-height: 1.9;
    color: #d8d4c9;
    letter-spacing: 0.01em;
  }

  /* ── Feedback panel ── */
  .feedback-panel {
    background: #0a0f0a;
    border: 1px solid #1a2a1a;
    border-top: 3px solid #4caf50;
    border-radius: 3px;
    overflow: hidden;
    margin: 1.2rem 0;
  }
  .feedback-header {
    background: #0d120d;
    border-bottom: 1px solid #1a2a1a;
    padding: 0.9rem 1.5rem;
  }
  .feedback-title {
    font-family: 'Syne', sans-serif;
    font-weight: 700;
    font-size: 0.85rem;
    color: #4caf50;
    letter-spacing: 0.08em;
    text-transform: uppercase;
  }
  .feedback-body {
    padding: 1.25rem 1.5rem;
    font-size: 0.78rem;
    line-height: 1.8;
    color: #9acc9a;
  }

  /* ── Divider ── */
  .section-divider {
    border: none;
    border-top: 1px solid #1a1a24;
    margin: 2rem 0;
  }

  /* ── Status bar ── */
  .status-bar {
    display: flex;
    align-items: center;
    gap: 0.5rem;
    padding: 0.5rem 0;
    font-size: 0.65rem;
    letter-spacing: 0.15em;
    color: #f0a500;
    text-transform: uppercase;
  }
  .status-dot {
    width: 6px; height: 6px;
    background: #f0a500;
    border-radius: 50%;
    animation: pulse 1.2s infinite;
  }
  @keyframes pulse {
    0%, 100% { opacity: 1; transform: scale(1); }
    50%       { opacity: 0.4; transform: scale(0.8); }
  }

  /* ── scrollbar styling ── */
  .result-body::-webkit-scrollbar { width: 3px; }
  .result-body::-webkit-scrollbar-track { background: #0a0a0f; }
  .result-body::-webkit-scrollbar-thumb { background: #2a2a38; border-radius: 2px; }

  /* ── Error ── */
  .error-box {
    background: #120a0a;
    border: 1px solid #3a1a1a;
    border-left: 3px solid #e53935;
    border-radius: 2px;
    padding: 1rem 1.25rem;
    font-size: 0.75rem;
    color: #e07070;
    letter-spacing: 0.02em;
  }
</style>
""", unsafe_allow_html=True)


# ── Session state init ──────────────────────────────────────────────────────────
for key in ["running", "state", "current_step", "error"]:
    if key not in st.session_state:
        st.session_state[key] = None if key != "running" else False


# ── Hero ────────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
  <div class="hero-label">Multi-Agent System</div>
  <h1 class="hero-title">Research<span>Mind</span></h1>
  <p class="hero-sub">search · scrape · write · critique</p>
</div>
""", unsafe_allow_html=True)


# ── Input section ───────────────────────────────────────────────────────────────
st.markdown('<div class="input-wrapper">', unsafe_allow_html=True)
st.markdown('<div class="input-label">Research Topic</div>', unsafe_allow_html=True)

col_input, col_btn = st.columns([5, 1])
with col_input:
    topic = st.text_input(
        label="",
        placeholder="e.g. Large Language Models in Healthcare 2024",
        label_visibility="collapsed",
        key="topic_input",
    )
with col_btn:
    st.markdown("<br>", unsafe_allow_html=True)
    run_btn = st.button("Run →", use_container_width=True)

st.markdown('</div>', unsafe_allow_html=True)


# ── Pipeline stages display ─────────────────────────────────────────────────────
STEPS = [
    ("01", "🔍", "Search Agent",   "Querying web for recent, reliable information"),
    ("02", "📄", "Reader Agent",   "Scraping top URLs for deeper content"),
    ("03", "✍️",  "Writer Chain",   "Drafting a structured research report"),
    ("04", "🧐", "Critic Chain",   "Reviewing and scoring the final report"),
]

def render_steps(active_idx=None, done_up_to=None):
    cols = st.columns(4)
    for i, (num, icon, name, desc) in enumerate(STEPS):
        css = "step-card"
        if done_up_to is not None and i < done_up_to:
            css += " done"
        elif active_idx == i:
            css += " active"
        with cols[i]:
            st.markdown(f"""
            <div class="{css}">
              <div class="step-header">
                <span class="step-icon">{icon}</span>
                <span class="step-num">STEP {num}</span>
              </div>
              <div class="step-name">{name}</div>
              <div class="step-desc">{desc}</div>
            </div>
            """, unsafe_allow_html=True)


# ── Run pipeline ────────────────────────────────────────────────────────────────
if run_btn:
    if not topic or not topic.strip():
        st.markdown('<div class="error-box">⚠ Please enter a research topic before running.</div>', unsafe_allow_html=True)
    else:
        st.session_state.running = True
        st.session_state.state  = None
        st.session_state.error  = None

        st.markdown('<hr class="section-divider">', unsafe_allow_html=True)

        # ── live step indicators
        steps_placeholder = st.empty()
        status_placeholder = st.empty()

        # partial results placeholders
        search_placeholder  = st.empty()
        scraped_placeholder = st.empty()

        def show_steps(active, done):
            with steps_placeholder.container():
                render_steps(active_idx=active, done_up_to=done)

        try:
            # import pipeline - adjust if your file is named differently
            from pipeline import run_research_pipeline

            # We monkey-patch to stream results live
            from agents import build_reader_agent, build_search_agent, writer_chain, critic_chain

            state = {}

            # ─ Step 1: Search ─────────────────────────────────────────
            show_steps(0, 0)
            status_placeholder.markdown(
                '<div class="status-bar"><div class="status-dot"></div>Search agent querying the web…</div>',
                unsafe_allow_html=True,
            )
            search_agent = build_search_agent()
            search_result = search_agent(f"Find recent, reliable and detailed information about: {topic}")
            state["search_results"] = search_result
            search_placeholder.markdown(f"""
            <div class="result-panel">
              <div class="result-header"><span class="result-tag">Search Results</span></div>
              <div class="result-body">{state['search_results']}</div>
            </div>
            """, unsafe_allow_html=True)

            # ─ Step 2: Reader ─────────────────────────────────────────
            show_steps(1, 1)
            status_placeholder.markdown(
                '<div class="status-bar"><div class="status-dot"></div>Reader agent scraping top URLs…</div>',
                unsafe_allow_html=True,
            )

            import re
            from tools import scrape_url

            try:
                # Extract only URLs from search results
                urls = re.findall(r'https?://\S+', state["search_results"])
                top_urls = urls[:3]

                reader_result = ""

                for url in top_urls:
                    # Skip bad sources
                    if "facebook" in url or "youtube" in url:
                        continue
                    try:
                        content = scrape_url.run(url)
                        reader_result += content + "\n\n"
                    except:
                        continue

                state["scraped_content"] = reader_result

                scraped_placeholder.markdown(f"""
                <div class="result-panel">
                  <div class="result-header"><span class="result-tag">Scraped Content</span></div>
                  <div class="result-body">{state['scraped_content']}</div>
                </div>
                """, unsafe_allow_html=True)

            except Exception as e:
                raise Exception(f"Reader agent failed: {str(e)}")

            # ─ Step 3: Writer ─────────────────────────────────────────
            show_steps(2, 2)
            status_placeholder.markdown(
                '<div class="status-bar"><div class="status-dot"></div>Writer drafting the report…</div>',
                unsafe_allow_html=True,
            )
            try:
                research_combined = (
                    f"SEARCH RESULTS:\n{state['search_results']}\n\n"
                    f"DETAILED SCRAPED CONTENT:\n{state['scraped_content']}"
                )
                state["report"] = writer_chain.invoke({
                    "topic": topic,
                    "C": research_combined
                })
            except Exception as e:
                raise Exception(f"Writer chain failed: {str(e)}")

            # ─ Step 4: Critic ─────────────────────────────────────────
            show_steps(3, 3)
            status_placeholder.markdown(
                '<div class="status-bar"><div class="status-dot"></div>Critic reviewing the report…</div>',
                unsafe_allow_html=True,
            )
            try:
                state["fedback"] = critic_chain.invoke({"report": state["report"]})
            except Exception as e:
                raise Exception(f"Critic chain failed: {str(e)}")

            # ─ Done ───────────────────────────────────────────────────
            show_steps(None, 4)
            status_placeholder.markdown(
                '<div class="status-bar" style="color:#4caf50"><div class="status-dot" style="background:#4caf50;animation:none"></div>Pipeline complete</div>',
                unsafe_allow_html=True,
            )
            st.session_state.state   = state
            st.session_state.running = False

        except ImportError as e:
            status_placeholder.empty()
            steps_placeholder.empty()
            st.session_state.error   = f"Import error: {e}\n\nMake sure pipeline.py and agents.py are in the same directory as app.py."
            st.session_state.running = False

        except Exception as e:
            status_placeholder.empty()
            steps_placeholder.empty()
            st.session_state.error   = str(e)
            st.session_state.running = False


# ── Show persisted error ────────────────────────────────────────────────────────
if st.session_state.error:
    st.markdown(f'<div class="error-box">⚠ {st.session_state.error}</div>', unsafe_allow_html=True)


# ── Show final results (persisted across reruns) ────────────────────────────────
if st.session_state.state:
    s = st.session_state.state

    st.markdown('<hr class="section-divider">', unsafe_allow_html=True)
    render_steps(active_idx=None, done_up_to=4)

    # search + scraped (collapsed expanders)
    with st.expander("🔍  Search Results", expanded=False):
        st.markdown(f"""
        <div class="result-panel">
          <div class="result-body">{s.get('search_results', '')}</div>
        </div>
        """, unsafe_allow_html=True)

    with st.expander("📄  Scraped Content", expanded=False):
        st.markdown(f"""
        <div class="result-panel">
          <div class="result-body">{s.get('scraped_content', '')}</div>
        </div>
        """, unsafe_allow_html=True)

    # Final report (prominent)
    st.markdown(f"""
    <div class="report-panel">
      <div class="report-header">
        <span class="report-title">✦ Final Research Report</span>
        <span style="font-size:0.6rem;color:#4a4a38;letter-spacing:0.15em;text-transform:uppercase;">Generated by Writer Chain</span>
      </div>
      <div class="report-body">{s.get('report', '')}</div>
    </div>
    """, unsafe_allow_html=True)

    # Critic feedback
    st.markdown(f"""
    <div class="feedback-panel">
      <div class="feedback-header">
        <span class="feedback-title">🧐 Critic Feedback</span>
      </div>
      <div class="feedback-body">{s.get('fedback', '')}</div>
    </div>
    """, unsafe_allow_html=True)

    # Download button
    st.markdown("<br>", unsafe_allow_html=True)
    full_output = (
        f"RESEARCH REPORT — {st.session_state.get('topic_input', 'Topic')}\n"
        f"{'='*60}\n\n"
        f"{s.get('report', '')}\n\n"
        f"{'='*60}\n"
        f"CRITIC FEEDBACK\n"
        f"{'='*60}\n\n"
        f"{s.get('fedback', '')}"
    )
    st.download_button(
        label="⬇  Download Report (.txt)",
        data=full_output,
        file_name=f"research_report.txt",
        mime="text/plain",
    )


# ── Empty state ─────────────────────────────────────────────────────────────────
if not st.session_state.state and not st.session_state.running and not st.session_state.error:
    st.markdown('<hr class="section-divider">', unsafe_allow_html=True)
    render_steps()
    st.markdown("""
    <div style="text-align:center;padding:3rem 0;color:#2a2a38;font-size:0.7rem;letter-spacing:0.2em;text-transform:uppercase;">
      Enter a topic above and press Run → to begin
    </div>
    """, unsafe_allow_html=True)