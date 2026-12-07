import streamlit as st


st.set_page_config(
    page_title="Research Studio",
    page_icon="🔎",
    layout="wide",
)

st.markdown(
    """
    <style>
    .block-container { max-width: 1120px; padding-top: 2.5rem; }
    .eyebrow {
        color: #64748b;
        font-size: 0.78rem;
        font-weight: 700;
        letter-spacing: 0.14em;
        text-transform: uppercase;
    }
    .hero {
        background: linear-gradient(120deg, #eff6ff 0%, #f5f3ff 100%);
        border: 1px solid #e0e7ff;
        border-radius: 18px;
        padding: 1.5rem 1.75rem;
        margin: 0.75rem 0 1.5rem;
    }
    .hero p { color: #475569; margin-bottom: 0; }
    </style>
    """,
    unsafe_allow_html=True,
)

with st.sidebar:
    st.title("🔎 Research Studio")
    st.caption("AI-powered research, from question to reviewed report.")
    st.divider()
    st.subheader("Your research workflow")
    st.markdown(
        "1. **Search** for recent, reliable sources\n"
        "2. **Read** relevant webpages\n"
        "3. **Write** a structured report\n"
        "4. **Review** the report critically"
    )
    st.divider()
    st.caption("Add your API keys to the project `.env` file before running research.")

st.markdown('<div class="eyebrow">Multi-agent research assistant</div>', unsafe_allow_html=True)
st.title("Turn a question into a research report")
st.markdown(
    '<div class="hero"><p>Enter a topic and the research agents will gather sources, '
    "read relevant material, draft a report, and provide a critical review.</p></div>",
    unsafe_allow_html=True,
)

with st.form("research_form"):
    topic = st.text_area(
        "What would you like to research?",
        placeholder="For example: How is generative AI changing healthcare?",
        height=100,
        help="A specific question or topic usually leads to a more useful report.",
    )
    submitted = st.form_submit_button("Start research", type="primary", use_container_width=True)

if submitted:
    if not topic.strip():
        st.error("Enter a research topic before starting.")
    else:
        with st.spinner("Researching your topic. This may take a few minutes..."):
            from src.pipeline.pipeline import run_research_pipeline

            st.session_state["research_result"] = run_research_pipeline(topic.strip())
            st.session_state["research_topic"] = topic.strip()
        st.success("Research complete.")

result = st.session_state.get("research_result")
if result:
    st.divider()
    st.subheader("Research results")
    st.caption(f"Topic: {st.session_state.get('research_topic', '')}")

    search_tab, reading_tab, report_tab, review_tab = st.tabs(
        ["Search results", "Source reading", "Final report", "Critical review"]
    )
    with search_tab:
        st.markdown(result["search_results"])
    with reading_tab:
        st.markdown(result["scraped_content"])
    with report_tab:
        st.markdown(result["report"])
        st.download_button(
            "Download report",
            data=result["report"],
            file_name="research-report.md",
            mime="text/markdown",
        )
    with review_tab:
        st.markdown(result["feedback"])
