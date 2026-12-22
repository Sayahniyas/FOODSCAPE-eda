
import streamlit as st

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="FOODSCAPE | Swiggy vs Zomato",
    page_icon="🍽️",
    layout="wide"
)

from theme import apply_theme

apply_theme(show_selector=True)

# --------------------------------------------------
# THEME COLOURS
# --------------------------------------------------

is_dark = st.session_state.get("site_theme", "Light") == "Dark"

if is_dark:
    bg = "#17130F"
    surface = "#241B15"
    text = "#FFF3E4"
    muted = "#C7B7A5"
    accent = "#F1B43C"
    red = "#EF6747"
    border = "#493629"
    card_bg = "#211A15"
    hero_overlay = "rgba(20, 14, 10, 0.78)"
else:
    bg = "#FFF9EF"
    surface = "#FFFFFF"
    text = "#30251D"
    muted = "#786757"
    accent = "#D99A23"
    red = "#D94C35"
    border = "#EADBC4"
    card_bg = "#FFFFFF"
    hero_overlay = "rgba(42, 29, 19, 0.76)"

# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown(
    f"""
    <style>

    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Montserrat:wght@600;700;800;900&display=swap');

    .block-container {{
        max-width: 1500px;
        padding-top: 1rem;
        padding-bottom: 2rem;
    }}

    .stApp {{
        background-color: {bg};
    }}

    /* NAVIGATION */

    .brand-title {{
        font-family: 'Montserrat', sans-serif;
        font-size: 27px;
        font-weight: 900;
        letter-spacing: -1.5px;
        color: {text};
    }}

    .brand-title span {{
        color: {red};
    }}

    .brand-caption {{
        font-size: 9px;
        color: {muted};
        font-weight: 700;
        letter-spacing: 2px;
    }}

    [data-testid="stPageLink"] a {{
        color: {text};
        font-size: 13px;
        font-weight: 700;
        border-radius: 25px;
    }}

    [data-testid="stPageLink"] a:hover {{
        color: {red};
    }}

    /* HERO CONTAINER */

    .st-key-hero {{
        background-image:
            linear-gradient(
                90deg,
                {hero_overlay} 0%,
                {hero_overlay} 48%,
                rgba(20, 14, 10, 0.25) 100%
            ),
            url("https://images.unsplash.com/photo-1568901346375-23c9450c58cd?w=1800&auto=format&fit=crop&q=85");
        background-size: cover;
        background-position: center;
        border: 1px solid {border};
        border-radius: 8px;
        padding: 3rem 3rem 2rem 3rem;
        min-height: 410px;
    }}

    /* HERO MAIN HEADLINE */

    .st-key-hero h1,
    .st-key-hero h1 span {{
        color: #FFF3D6 !important;
        font-family: 'Montserrat', sans-serif;
        font-size: clamp(38px, 5vw, 66px);
        line-height: 1.05;
        font-weight: 900;
        letter-spacing: -2px;
        text-shadow: 0 2px 12px rgba(0, 0, 0, 0.45);
    }}

    .st-key-hero h3 {{
        color: #F3B83E !important;
    }}

    .st-key-hero p {{
        color: #F0E4D5 !important;
        line-height: 1.8;
    }}

    .st-key-hero [data-testid="stCaptionContainer"] {{
        color: #F3B83E !important;
    }}

    /* BUTTONS */

    .stButton button {{
        background-color: {red};
        color: white;
        border: none;
        border-radius: 30px;
        font-weight: 800;
        padding: 10px 22px;
        transition: 0.2s ease;
    }}

    .stButton button:hover {{
        background-color: {accent};
        color: #25180F;
        transform: translateY(-2px);
    }}

    /* SECTION HEADINGS */

    .section-kicker {{
        color: {red};
        font-size: 10px;
        font-weight: 900;
        letter-spacing: 2px;
    }}

    .section-heading {{
        color: {text};
        font-family: 'Montserrat', sans-serif;
        font-size: 26px;
        font-weight: 800;
        letter-spacing: -0.7px;
    }}

    .section-description {{
        color: {muted};
        font-size: 13px;
        line-height: 1.7;
    }}

    /* FEATURE CARDS */

    .st-key-feature1,
    .st-key-feature2,
    .st-key-feature3,
    .st-key-feature4 {{
        background: {card_bg};
        border: 1px solid {border};
        border-radius: 13px;
        padding: 20px;
        min-height: 195px;
        transition: 0.2s ease;
    }}

    .st-key-feature1:hover,
    .st-key-feature2:hover,
    .st-key-feature3:hover,
    .st-key-feature4:hover {{
        border-color: {accent};
        transform: translateY(-4px);
    }}

    .st-key-feature1 h3,
    .st-key-feature2 h3,
    .st-key-feature3 h3,
    .st-key-feature4 h3 {{
        color: {text} !important;
        font-size: 17px;
    }}

    .st-key-feature1 p,
    .st-key-feature2 p,
    .st-key-feature3 p,
    .st-key-feature4 p {{
        color: {muted} !important;
        font-size: 12px;
        line-height: 1.6;
    }}

    /* PLATFORM CARDS */

    .st-key-swiggy,
    .st-key-zomato,
    .st-key-comparison {{
        background: {surface};
        border: 1px solid {border};
        border-radius: 13px;
        padding: 20px;
        min-height: 140px;
    }}

    .st-key-swiggy h3,
    .st-key-zomato h3,
    .st-key-comparison h3 {{
        color: {text} !important;
        font-size: 18px;
    }}

    .st-key-swiggy p,
    .st-key-zomato p,
    .st-key-comparison p {{
        color: {muted} !important;
        font-size: 12px;
        line-height: 1.6;
    }}

    /* FOOTER */

    .footer-text {{
        color: {muted};
        text-align: center;
        font-size: 11px;
        letter-spacing: 1px;
    }}

    </style>
    """,
    unsafe_allow_html=True
)

# --------------------------------------------------
# TOP NAVIGATION
# --------------------------------------------------

nav1, nav2, nav3, nav4, nav5 = st.columns(
    [1.8, 1, 1.2, 1, 1.1],
    vertical_alignment="center"
)

with nav1:
    st.markdown(
        f"""
        <div class="brand-title">FOOD<span>SCAPE</span></div>
        <div class="brand-caption">SWIGGY VS ZOMATO</div>
        """,
        unsafe_allow_html=True
    )

with nav2:
    st.page_link(
        "pages/00_Home.py",
        label="Home"
    )

with nav3:
    st.page_link(
        "pages/02_Most_Ordered_Foods.py",
        label="Food Trends"
    )

with nav4:
    st.page_link(
        "pages/06_Compare_Platforms.py",
        label="Compare"
    )

with nav5:
    st.page_link(
        "pages/07_About_Me.py",
        label="Our Team"
    )

st.divider()

# --------------------------------------------------
# HERO SECTION
# --------------------------------------------------

with st.container(key="hero"):

    st.caption("FOOD DELIVERY  ·  DATA ANALYTICS")

    st.title("BEYOND THE MENU.")

    st.markdown("### INSIDE THE DATA.")

    st.write(
        """
        A data-driven exploration of food delivery,
        customer behaviour and ordering trends.

        Discover what makes a better food experience.
        """
    )

    st.markdown(
        """
        **:orange[SWIGGY]**　 VS　 **:red[ZOMATO]**
        """
    )

    if st.button("EXPLORE THE DATA  →", key="hero_explore"):
        st.switch_page("pages/06_Compare_Platforms.py")

# --------------------------------------------------
# FEATURE INTRODUCTION
# --------------------------------------------------

st.write("")

st.markdown(
    '<div class="section-kicker">01 / THE PROJECT</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-heading">Behind Every Order, There\'s Data.</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-description">Explore the different dimensions of the food delivery experience.</div>',
    unsafe_allow_html=True
)

st.write("")

# --------------------------------------------------
# FOUR FEATURE CARDS
# --------------------------------------------------

col1, col2, col3, col4 = st.columns(4, gap="medium")

with col1:
    with st.container(key="feature1"):
        st.caption("01")
        st.markdown("## 🍕")
        st.subheader("Food Trends")
        st.write(
            "Discover popular food categories, ordering patterns and customer preferences."
        )

with col2:
    with st.container(key="feature2"):
        st.caption("02")
        st.markdown("## 🚚")
        st.subheader("Delivery Insights")
        st.write(
            "Investigate delivery times, delays and platform efficiency."
        )

with col3:
    with st.container(key="feature3"):
        st.caption("03")
        st.markdown("## ⭐")
        st.subheader("Customer Insights")
        st.write(
            "Explore customer ratings, satisfaction and ordering behaviour."
        )

with col4:
    with st.container(key="feature4"):
        st.caption("04")
        st.markdown("## ⚖️")
        st.subheader("Platform Comparison")
        st.write(
            "Compare Swiggy and Zomato across important performance metrics."
        )

# --------------------------------------------------
# PLATFORM EXPLORATION
# --------------------------------------------------

st.write("")
st.write("")

st.markdown(
    '<div class="section-kicker">02 / THE PLATFORMS</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-heading">Two Platforms. One Food World.</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-description">Explore each platform individually or compare them side by side.</div>',
    unsafe_allow_html=True
)

st.write("")

swiggy_col, zomato_col, compare_col = st.columns(3, gap="medium")

with swiggy_col:
    with st.container(key="swiggy"):
        st.subheader("🧡 Swiggy Analysis")
        st.write(
            "Explore ordering patterns, delivery performance and customer ratings."
        )

    st.page_link(
        "pages/04_Swiggy.py",
        label="Explore Swiggy →",
        use_container_width=True
    )

with zomato_col:
    with st.container(key="zomato"):
        st.subheader("❤️ Zomato Analysis")
        st.write(
            "Explore ordering patterns, delivery performance and customer ratings."
        )

    st.page_link(
        "pages/05_Zomato.py",
        label="Explore Zomato →",
        use_container_width=True
    )

with compare_col:
    with st.container(key="comparison"):
        st.subheader("⚖️ Head-to-Head")
        st.write(
            "Compare both platforms across food delivery and customer experience metrics."
        )

    st.page_link(
        "pages/06_Compare_Platforms.py",
        label="Compare Platforms →",
        use_container_width=True
    )

# --------------------------------------------------
# DATA TRANSPARENCY
# --------------------------------------------------

st.write("")

st.warning(
    """
    **DATA TRANSPARENCY**

    This demonstration currently uses simulated data.
    It does not represent actual Swiggy or Zomato performance.
    Real-world comparisons will identify their data sources,
    collection dates and limitations.
    """
)

# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.markdown(
    f"""
    <div class="footer-text">
        FOODSCAPE · SWIGGY VS ZOMATO
        <br><br>
        A STUDENT-LED EXPLORATORY DATA ANALYSIS PROJECT
    </div>
    """,
    unsafe_allow_html=True
)
