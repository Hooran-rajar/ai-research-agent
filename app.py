
import os
import streamlit as st

from research_agent.crew import generate_research_report


# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(

    page_title="AI Research Assistant",

    page_icon="🔬",

    layout="wide",

    initial_sidebar_state="expanded"
)


# ==========================================
# 2. CUSTOM CSS
# ==========================================

st.markdown("""
<style>

.stApp {
    background-color: #F8FAFC;
}

.block-container {
    max-width: 1200px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

.hero {
    background: linear-gradient(
        120deg,
        #0F172A,
        #1E3A8A
    );

    padding: 38px;

    border-radius: 16px;

    color: white;

    margin-bottom: 28px;
}

.hero h1 {
    color: white;
    font-size: 36px;
    font-weight: 700;
}

.hero p {
    color: #CBD5E1;
    font-size: 16px;
}

.section-title {
    color: #0F172A;
    font-size: 23px;
    font-weight: 700;
}

.stButton > button,
.stFormSubmitButton > button {
    background-color: #0284C7;
    color: white;
    border: none;
    border-radius: 9px;
    font-weight: 600;
    min-height: 45px;
}

.stButton > button:hover,
.stFormSubmitButton > button:hover {
    background-color: #0369A1;
    color: white;
    border: none;
}

div[data-testid="stTextArea"] textarea {
    border-radius: 10px;
}

div[data-testid="stSelectbox"] {
    border-radius: 10px;
}

.report-container {
    background-color: white;
    padding: 25px;
    border-radius: 12px;
}

.footer {
    text-align: center;
    color: #64748B;
    padding-top: 30px;
    font-size: 13px;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# 3. API KEY CONFIGURATION
# ==========================================

def get_api_key():

    try:

        return st.secrets.get("GROQ_API_KEY", "")

    except Exception:

        return ""


# ==========================================
# 4. SESSION STATE
# ==========================================

if "report" not in st.session_state:

    st.session_state.report = None


if "topic" not in st.session_state:

    st.session_state.topic = ""


if "report_length" not in st.session_state:

    st.session_state.report_length = "Medium"


# ==========================================
# 5. SIDEBAR
# ==========================================

with st.sidebar:

    st.title("🔬 Research AI")

    st.caption("AI-Powered Research Assistant")

    st.divider()

    st.subheader("About")

    st.write(
        """
        An AI research assistant that searches online
        information, analyzes findings and generates
        structured research reports.
        """
    )

    st.divider()

    st.subheader("Technology Stack")

    st.markdown("""
    - CrewAI
    - Groq GPT-OSS 120B
    - DuckDuckGo
    - Streamlit
    - Python
    """)

    st.divider()

    st.subheader("Research Process")

    st.markdown("""
    1. Enter a research topic.
    2. Search the internet.
    3. Analyze findings.
    4. Generate a report.
    5. Download your report.
    """)

    st.divider()

    st.caption("Version 1.0.0")


# ==========================================
# 6. MAIN HEADER
# ==========================================

st.markdown("""
<div class="hero">

    <h1>AI Research Assistant</h1>

    <p>
        Discover information, explore research topics
        and generate professional research reports
        using an AI-powered research agent.
    </p>

</div>
""", unsafe_allow_html=True)


# ==========================================
# 7. INTRODUCTION
# ==========================================

st.markdown(
    '<div class="section-title">Start Your Research</div>',
    unsafe_allow_html=True
)

st.write(
    "Enter a research topic and configure your report."
)


# ==========================================
# 8. RESEARCH FORM
# ==========================================

with st.form("research_form"):

    topic = st.text_area(

        "Research Topic",

        placeholder=(
            "Example: Applications of Artificial "
            "Intelligence in Healthcare"
        ),

        height=120,

        max_chars=500
    )

    col1, col2 = st.columns(2)

    with col1:

        report_length = st.selectbox(

            "Report Length",

            options=[
                "Short",
                "Medium",
                "Comprehensive"
            ],

            index=1
        )

    with col2:

        st.selectbox(

            "AI Model",

            options=[
                "GPT-OSS 120B"
            ],

            disabled=True
        )

    generate_button = st.form_submit_button(

        "🔍 Generate Research Report",

        use_container_width=True
    )


# ==========================================
# 9. GENERATE RESEARCH REPORT
# ==========================================

if generate_button:

    if not topic.strip():

        st.warning(
            "Please enter a research topic first."
        )

    elif len(topic.strip()) < 5:

        st.warning(
            "Please enter a more descriptive research topic."
        )

    else:

        api_key = get_api_key()

        if not api_key:

            st.error(
                "Groq API key is missing. "
                "Please configure GROQ_API_KEY "
                "in Streamlit Cloud Secrets."
            )

        else:

            # Make API key available to CrewAI
            os.environ["GROQ_API_KEY"] = api_key

            # Clear previous report
            st.session_state.report = None

            try:

                with st.spinner(
                    "Your research agent is searching "
                    "and analyzing information..."
                ):

                    report = generate_research_report(

                        topic=topic.strip(),

                        report_length=report_length
                    )

                    if not report or not report.strip():

                        raise ValueError(
                            "The agent returned an empty report."
                        )

                    st.session_state.report = report

                    st.session_state.topic = topic.strip()

                    st.session_state.report_length = report_length

                st.success(
                    "Your research report has been generated!"
                )

            except Exception as error:

                st.error(
                    "Unable to generate your report. "
                    "Please try again."
                )

                with st.expander("Technical error details"):

                    st.code(str(error))


# ==========================================
# 10. DISPLAY GENERATED REPORT
# ==========================================

if st.session_state.report:

    st.divider()

    st.markdown(
        '<div class="section-title">📄 Research Report</div>',
        unsafe_allow_html=True
    )

    st.caption(
        f"Topic: {st.session_state.topic}"
    )

    st.caption(
        f"Report Length: {st.session_state.report_length}"
    )

    # Display report
    st.markdown(
        st.session_state.report
    )

    st.divider()

    # Download report
    st.download_button(

        label="⬇️ Download Research Report",

        data=st.session_state.report,

        file_name="research_report.md",

        mime="text/markdown",

        use_container_width=True
    )


# ==========================================
# 11. FOOTER
# ==========================================

st.markdown("""
<div class="footer">

    AI Research Assistant

    <br>

    Built with CrewAI, Groq and Streamlit

    <br>

    © 2026 AI Research Assistant

</div>
""", unsafe_allow_html=True)
