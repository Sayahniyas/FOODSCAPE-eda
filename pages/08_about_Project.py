
import streamlit as st
from theme import apply_theme

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="About This Project | Swiggy vs Zomato",
    page_icon="📊",
    layout="wide"
)

apply_theme()

# --------------------------------------------------
# PAGE HEADER
# --------------------------------------------------

st.title("📊 About This Project")

st.markdown(
    """
    Explore the purpose, research questions, methodology and
    technologies behind our comparative food delivery analysis.
    """
)

st.markdown("---")

# --------------------------------------------------
# PROJECT INTRODUCTION
# --------------------------------------------------

st.subheader("🍽️ Introduction")

st.write(
    """
    Food delivery platforms have become an important part of
    everyday life. Swiggy and Zomato are two major food delivery
    platforms in India.

    This project explores food ordering patterns, customer behaviour,
    pricing, ratings and delivery performance to understand how
    these platforms compare.
    """
)

# --------------------------------------------------
# PROJECT OVERVIEW CARDS
# --------------------------------------------------

st.markdown("### Project at a Glance")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Platforms Analysed", "02")

with col2:
    st.metric("Project Type", "Comparative EDA")

with col3:
    st.metric("Team Members", "06")

st.markdown("---")

# --------------------------------------------------
# PROBLEM STATEMENT
# --------------------------------------------------

st.subheader("🎯 Problem Statement")

st.write(
    """
    Customers often compare food delivery platforms before placing
    an order. Differences in pricing, discounts, delivery time and
    customer ratings can make choosing a platform difficult.

    Our project aims to analyse these factors and present the
    findings through an interactive website.
    """
)

# --------------------------------------------------
# OBJECTIVES
# --------------------------------------------------

st.subheader("🚀 Project Objectives")

objectives = [
    "Analyse food ordering patterns.",
    "Explore popular food categories.",
    "Study customer ratings and satisfaction.",
    "Examine delivery performance.",
    "Compare Swiggy and Zomato.",
    "Present insights through interactive visualisations."
]

for objective in objectives:
    st.markdown(f"- {objective}")

st.markdown("---")

# --------------------------------------------------
# RESEARCH QUESTIONS
# --------------------------------------------------

st.subheader("🔍 Research Questions")

questions = [
    "What food categories are ordered most frequently?",
    "How do Swiggy and Zomato compare?",
    "How does delivery time vary between platforms?",
    "What patterns can be observed in customer ratings?",
    "Which factors may influence customer ordering behaviour?"
]

for i, question in enumerate(questions, 1):
    st.markdown(f"**{i}.** {question}")

# --------------------------------------------------
# TOOLS AND TECHNOLOGIES
# --------------------------------------------------

st.markdown("---")
st.subheader("💻 Tools & Technologies")

tools = [
    ("Python", "Data analysis and processing."),
    ("Pandas", "Data cleaning and manipulation."),
    ("NumPy", "Numerical operations."),
    ("Matplotlib", "Data visualisation."),
    ("Seaborn", "Statistical visualisation."),
    ("Streamlit", "Interactive website development."),
    ("GitHub", "Project collaboration and version control.")
]

for name, description in tools:
    with st.container(border=True):
        st.markdown(f"**{name}**")
        st.caption(description)

# --------------------------------------------------
# METHODOLOGY
# --------------------------------------------------

st.markdown("---")
st.subheader("⚙️ Project Methodology")

steps = [
    "Data collection",
    "Data cleaning and preprocessing",
    "Exploratory Data Analysis (EDA)",
    "Data visualisation",
    "Platform comparison",
    "Interpretation of findings",
    "Presentation of results"
]

for i, step in enumerate(steps, 1):
    st.markdown(f"**Step {i}** — {step}")

# --------------------------------------------------
# DATASET AND LIMITATIONS
# --------------------------------------------------

st.markdown("---")
st.subheader("📁 Dataset & Limitations")

st.warning(
    """
    **Important data note**

    The dataset currently used for development contains simulated
    data. It is intended for testing the website and analysis workflow.

    It does not represent verified real-world Swiggy or Zomato
    customer transactions or platform performance.

    Actual findings require suitable real-world data with documented
    sources, coverage and limitations.
    """
)

# --------------------------------------------------
# FUTURE IMPROVEMENTS
# --------------------------------------------------

st.markdown("---")
st.subheader("🔮 Future Improvements")

improvements = [
    "Incorporate verified real-world datasets.",
    "Expand food and restaurant comparisons.",
    "Add user accounts and personalised dashboards.",
    "Allow users to save favourite foods and restaurants.",
    "Improve filtering and comparison features."
]

for item in improvements:
    st.markdown(f"- {item}")

# --------------------------------------------------
# PROJECT TEAM
# --------------------------------------------------

st.markdown("---")
st.subheader("👥 Project Team")

st.write(
    """
    This project is being developed collaboratively by a team
    of six members, with contributions towards research,
    data analysis, visualisation and website development.
    """
)

st.info(
    "Individual team member profiles, contributions and "
    "professional links will be available on our About Me page."
)

# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.markdown("---")

st.caption(
    "Swiggy vs Zomato | Comparative Exploratory Data Analysis Project"
)
