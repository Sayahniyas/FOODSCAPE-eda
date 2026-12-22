
import streamlit as st
import pandas as pd
from pathlib import Path

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Popular Restaurants | Swiggy vs Zomato",
    page_icon="🍽️",
    layout="wide"
)

from theme import apply_theme

apply_theme()

# --------------------------------------------------
# THEME COLOURS
# --------------------------------------------------

is_dark = st.session_state.get("site_theme", "Light") == "Dark"

if is_dark:
    card_bg = "#242522"
    card_border = "#3C3A34"
    heading_colour = "#D99B35"
    body_colour = "#F4EEE3"
    muted_colour = "#B8B0A2"
else:
    card_bg = "#FFFFFF"
    card_border = "#F1E3C8"
    heading_colour = "#C64A32"
    body_colour = "#352B20"
    muted_colour = "#806F5C"

# --------------------------------------------------
# CUSTOM CARD STYLING
# --------------------------------------------------

st.markdown(
    f"""
    <style>
    .restaurant-card {{
        background-color: {card_bg};
        padding: 24px;
        border-radius: 16px;
        border: 1px solid {card_border};
        min-height: 155px;
        margin-bottom: 18px;
    }}

    .restaurant-card h3 {{
        color: {heading_colour} !important;
        font-size: 20px;
        margin-bottom: 12px;
    }}

    .restaurant-card p {{
        color: {body_colour} !important;
        font-size: 15px;
        line-height: 1.6;
    }}

    .section-note {{
        color: {muted_colour} !important;
        font-size: 14px;
    }}
    </style>
    """,
    unsafe_allow_html=True
)

# --------------------------------------------------
# LOAD DATA
# --------------------------------------------------

DATA_PATH = (
    Path(__file__).parent.parent
    / "data"
    / "sample_simulated_orders.csv"
)

@st.cache_data
def load_data():
    return pd.read_csv(DATA_PATH)

df = load_data()

# --------------------------------------------------
# PAGE HEADER
# --------------------------------------------------

st.title("🍽️ Popular Restaurants")
st.subheader("Discover restaurant trends across food delivery platforms.")

st.markdown(
    """
    Explore restaurant popularity, customer ratings,
    pricing and location-based trends.
    """
)

st.warning(
    "DATA LIMITATION: Our current simulated dataset does not "
    "contain restaurant names or restaurant-level information. "
    "Actual restaurant rankings are therefore not available yet."
)

st.divider()

# --------------------------------------------------
# INTRODUCTION
# --------------------------------------------------

st.header("Find Your Next Favourite Restaurant")

st.write(
    """
    Which restaurants are popular? Where can customers find
    better value? Which restaurants receive higher ratings?

    This section is designed to help visitors explore restaurant
    popularity, ratings and pricing across Swiggy and Zomato.
    """
)

st.divider()

# --------------------------------------------------
# RESTAURANT INSIGHTS
# --------------------------------------------------

st.header("🔎 What Can You Discover?")

st.caption(
    "These are the main areas of restaurant analysis planned for this project."
)

col1, col2 = st.columns(2)

with col1:

    st.markdown(
        """
        <div class="restaurant-card">
            <h3>⭐ Top Rated Restaurants</h3>
            <p>
                Discover restaurants with the highest
                customer ratings.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown(
        """
        <div class="restaurant-card">
            <h3>💰 Price Comparison</h3>
            <p>
                Compare average order prices and
                identify better-value options.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

with col2:

    st.markdown(
        """
        <div class="restaurant-card">
            <h3>🔥 Most Popular Restaurants</h3>
            <p>
                Explore restaurants with the highest
                number of orders.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown(
        """
        <div class="restaurant-card">
            <h3>📍 Location Analysis</h3>
            <p>
                Explore restaurant trends across
                different cities.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

st.divider()

# --------------------------------------------------
# RESTAURANT EXPLORER
# --------------------------------------------------

st.header("🔍 Restaurant Explorer")

st.write(
    "Choose your preferred platform and ranking criteria."
)

col1, col2 = st.columns(2)

with col1:
    selected_platform = st.selectbox(
        "Choose a platform",
        ["All Platforms", "Swiggy", "Zomato"]
    )

with col2:
    selected_sort = st.selectbox(
        "Sort restaurants by",
        [
            "Popularity",
            "Customer Rating",
            "Average Price"
        ]
    )

st.info(
    f"""
    **Your selection**

    Platform: {selected_platform}

    Ranking preference: {selected_sort}

    Restaurant rankings cannot be displayed yet because
    the current dataset does not contain restaurant-level data.
    """
)

st.divider()

# --------------------------------------------------
# COMING SOON
# --------------------------------------------------

st.header("📊 Restaurant Insights Coming Soon")

col1, col2 = st.columns(2)

with col1:
    st.markdown(
        """
        - Restaurant ranking tables
        - Customer rating comparisons
        - Average price analysis
        """
    )

with col2:
    st.markdown(
        """
        - City-wise restaurant trends
        - Platform-wise restaurant comparisons
        - Restaurant popularity analysis
        """
    )

st.divider()

# --------------------------------------------------
# DATA TRANSPARENCY
# --------------------------------------------------

st.success(
    "Our goal: Help customers discover restaurants using "
    "reliable and properly documented data."
)

st.caption(
    "Restaurant rankings will be introduced only after "
    "a suitable dataset with documented sources and limitations is obtained."
)
