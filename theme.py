
import streamlit as st


def apply_theme(show_selector=False):

    # --------------------------------------------------
    # 1. PERMANENT THEME SETTINGS
    # --------------------------------------------------

    if "site_theme" not in st.session_state:
        st.session_state.site_theme = "Light"

    # --------------------------------------------------
    # 2. THEME SELECTOR - HOME PAGE ONLY
    # --------------------------------------------------

    if show_selector:

        # Keep the radio widget synchronised with saved theme
        if "theme_selector" not in st.session_state:
            st.session_state.theme_selector = st.session_state.site_theme

        def update_theme():
            st.session_state.site_theme = st.session_state.theme_selector

        st.sidebar.markdown("### Appearance")

        st.sidebar.radio(
            "Choose your theme",
            ["Light", "Dark"],
            key="theme_selector",
            horizontal=True,
            on_change=update_theme
        )

    # Always read the permanent theme setting
    theme = st.session_state.site_theme

    # --------------------------------------------------
    # 3. COLOUR PALETTE
    # --------------------------------------------------

    if theme == "Light":
        colors = {
            "background": "#FFF9ED",
            "surface": "#FFFFFF",
            "text": "#302D27",
            "muted": "#756E62",
            "accent": "#E9AE35",
            "border": "#F0E3C9",
            "sidebar": "#FFF0D2",
            "input": "#FFFFFF",
            "alert": "#FFF3D6",
            "code": "#F3EBDD",
        }

    else:
        colors = {
            "background": "#171817",
            "surface": "#242522",
            "text": "#F4EEE3",
            "muted": "#C4BBAE",
            "accent": "#D99B35",
            "border": "#49463E",
            "sidebar": "#20211F",
            "input": "#2D2E2A",
            "alert": "#343027",
            "code": "#302F2A",
        }

    # --------------------------------------------------
    # 4. GLOBAL THEME CSS
    # --------------------------------------------------

    st.markdown(
        f"""
        <style>

        /* MAIN PAGE BACKGROUND */

        .stApp,
        [data-testid="stAppViewContainer"],
        [data-testid="stMain"] {{
            background-color: {colors["background"]} !important;
            color: {colors["text"]} !important;
        }}

        [data-testid="stHeader"],
        [data-testid="stToolbar"] {{
            background-color: {colors["background"]} !important;
        }}

        /* SIDEBAR */

        [data-testid="stSidebar"],
        [data-testid="stSidebar"] > div:first-child {{
            background-color: {colors["sidebar"]} !important;
        }}

        [data-testid="stSidebar"] p,
        [data-testid="stSidebar"] label,
        [data-testid="stSidebar"] h1,
        [data-testid="stSidebar"] h2,
        [data-testid="stSidebar"] h3 {{
            color: {colors["text"]} !important;
        }}

        /* GENERAL TEXT */

        .stApp h1,
        .stApp h2,
        .stApp h3,
        .stApp h4,
        .stApp p,
        .stApp label,
        .stApp li {{
            color: {colors["text"]};
        }}

        .stApp small,
        [data-testid="stCaptionContainer"],
        [data-testid="stCaptionContainer"] p {{
            color: {colors["muted"]} !important;
        }}

        /* METRICS */

        [data-testid="stMetric"] {{
            background-color: {colors["surface"]} !important;
            border: 1px solid {colors["border"]} !important;
            padding: 18px;
            border-radius: 14px;
        }}

        [data-testid="stMetricLabel"],
        [data-testid="stMetricDelta"] {{
            color: {colors["muted"]} !important;
        }}

        [data-testid="stMetricValue"] {{
            color: {colors["text"]} !important;
        }}

        /* ALERTS */

        [data-testid="stAlert"] {{
            background-color: {colors["alert"]} !important;
            border: 1px solid {colors["border"]} !important;
            border-radius: 12px;
        }}

        [data-testid="stAlert"] p,
        [data-testid="stAlert"] span,
        [data-testid="stAlert"] div {{
            color: {colors["text"]} !important;
        }}

        /* TEXT INPUTS */

        .stTextInput input,
        .stNumberInput input,
        .stDateInput input,
        .stTextArea textarea {{
            background-color: {colors["input"]} !important;
            color: {colors["text"]} !important;
            border: 1px solid {colors["border"]} !important;
        }}

        .stTextInput input::placeholder,
        .stTextArea textarea::placeholder {{
            color: {colors["muted"]} !important;
            opacity: 1;
        }}

        /* SELECT BOXES AND MULTISELECT */

        [data-baseweb="select"] > div {{
            background-color: {colors["input"]} !important;
            border-color: {colors["border"]} !important;
            color: {colors["text"]} !important;
        }}

        [data-baseweb="select"] span {{
            color: {colors["text"]} !important;
        }}

        [data-baseweb="popover"],
        [data-baseweb="menu"] {{
            background-color: {colors["surface"]} !important;
            border-color: {colors["border"]} !important;
        }}

        [role="option"] {{
            color: {colors["text"]} !important;
        }}

        /* CHECKBOXES AND RADIO BUTTONS */

        [data-testid="stCheckbox"] label,
        [data-testid="stRadio"] label {{
            color: {colors["text"]} !important;
        }}

        /* EXPANDERS */

        [data-testid="stExpander"] {{
            background-color: {colors["surface"]} !important;
            border: 1px solid {colors["border"]} !important;
            border-radius: 12px;
        }}

        [data-testid="stExpander"] summary {{
            color: {colors["text"]} !important;
        }}

        /* TABLES */

        [data-testid="stDataFrame"],
        [data-testid="stTable"] {{
            background-color: {colors["surface"]} !important;
            border: 1px solid {colors["border"]} !important;
            border-radius: 10px;
        }}

        /* CODE BLOCKS */

        [data-testid="stCode"],
        .stCodeBlock,
        pre {{
            background-color: {colors["code"]} !important;
            color: {colors["text"]} !important;
            border: 1px solid {colors["border"]};
            border-radius: 10px;
        }}

        /* BUTTONS */

        .stButton button,
        .stDownloadButton button {{
            background-color: {colors["accent"]};
            color: #25221D !important;
            border: none;
            border-radius: 10px;
            font-weight: 600;
        }}

        .stButton button:hover,
        .stDownloadButton button:hover {{
            border: 1px solid {colors["text"]};
            opacity: 0.9;
        }}

        /* TABS */

        [data-testid="stTabs"] button {{
            color: {colors["text"]} !important;
        }}

        /* SLIDERS AND PROGRESS */

        [data-testid="stSlider"] label {{
            color: {colors["text"]} !important;
        }}

        [data-testid="stProgress"] > div {{
            background-color: {colors["border"]};
        }}

        /* DIVIDERS */

        hr {{
            border-color: {colors["border"]} !important;
        }}

        </style>
        """,
        unsafe_allow_html=True
    )
