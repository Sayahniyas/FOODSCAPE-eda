
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Swiggy Analysis | Swiggy vs Zomato",
    page_icon="🧡",
    layout="wide"
)

from theme import apply_theme
apply_theme()

# --------------------------------------------------
# THEME COLOURS
# --------------------------------------------------

is_dark = st.session_state.get("site_theme", "Light") == "Dark"

if is_dark:
    COLORS = {
        "background": "#171817",
        "surface": "#242522",
        "text": "#F4EEE3",
        "muted": "#C4BBAE",
        "border": "#49463E",
        "accent": "#E58B45",
        "secondary": "#D99B35",
        "notice_bg": "#343027",
        "notice_border": "#D99B35",
        "grid": "#48463F",
    }
else:
    COLORS = {
        "background": "#FFF9ED",
        "surface": "#FFFFFF",
        "text": "#302D27",
        "muted": "#756E62",
        "border": "#F0E3C9",
        "accent": "#FC8019",
        "secondary": "#E9AE35",
        "notice_bg": "#FFF0D2",
        "notice_border": "#E9AE35",
        "grid": "#E9DEC9",
    }

# --------------------------------------------------
# PAGE STYLING
# --------------------------------------------------

st.markdown(
    f"""
    <style>

    .page-description {{
        color: {COLORS["muted"]} !important;
        font-size: 16px;
        margin-bottom: 18px;
    }}

    .custom-notice {{
        background-color: {COLORS["notice_bg"]};
        color: {COLORS["text"]} !important;
        border: 1px solid {COLORS["notice_border"]};
        padding: 18px 22px;
        border-radius: 14px;
        margin: 18px 0;
        line-height: 1.7;
    }}

    .custom-notice strong,
    .custom-notice p {{
        color: {COLORS["text"]} !important;
    }}

    .section-card {{
        background-color: {COLORS["surface"]};
        border: 1px solid {COLORS["border"]};
        padding: 18px;
        border-radius: 14px;
        margin-bottom: 12px;
    }}

    .section-card h4 {{
        color: {COLORS["text"]} !important;
    }}

    [data-testid="stMetric"] {{
        background-color: {COLORS["surface"]} !important;
        border: 1px solid {COLORS["border"]} !important;
        padding: 18px;
        border-radius: 14px;
    }}

    [data-testid="stMetricLabel"],
    [data-testid="stMetricValue"],
    [data-testid="stMetricDelta"] {{
        color: {COLORS["text"]} !important;
    }}

    [data-testid="stDataFrame"],
    [data-testid="stTable"] {{
        border: 1px solid {COLORS["border"]};
        border-radius: 10px;
        overflow: hidden;
    }}

    .stDownloadButton button {{
        background-color: {COLORS["accent"]} !important;
        color: #25221D !important;
        border: none;
        border-radius: 10px;
        font-weight: 600;
    }}

    </style>
    """,
    unsafe_allow_html=True
)

# --------------------------------------------------
# CHART STYLING
# --------------------------------------------------

def style_chart(fig, ax):

    fig.patch.set_facecolor(COLORS["surface"])
    ax.set_facecolor(COLORS["surface"])

    ax.tick_params(colors=COLORS["text"])

    ax.xaxis.label.set_color(COLORS["text"])
    ax.yaxis.label.set_color(COLORS["text"])

    ax.title.set_color(COLORS["text"])

    for spine in ax.spines.values():
        spine.set_color(COLORS["border"])

    ax.grid(
        color=COLORS["grid"],
        alpha=0.5
    )

    ax.set_axisbelow(True)

    fig.tight_layout()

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
    return pd.read_csv(
        DATA_PATH,
        parse_dates=["order_date"]
    )

df = load_data()

# Select Swiggy records

swiggy_df = df[
    df["platform"].str.lower() == "swiggy"
].copy()

# --------------------------------------------------
# PAGE HEADER
# --------------------------------------------------

st.title("🧡 Swiggy Analysis")

st.markdown(
    """
    <p class="page-description">
    Explore ordering patterns, customer ratings, food preferences
    and delivery performance within the Swiggy sample dataset.
    </p>
    """,
    unsafe_allow_html=True
)

# Custom notice instead of st.warning()

st.markdown(
    """
    <div class="custom-notice">
        <strong>⚠️ DEMONSTRATION DATA</strong>
        <p>
        This page uses simulated data for educational and development
        purposes. It does not represent actual Swiggy customer
        transactions or company performance.
        </p>
    </div>
    """,
    unsafe_allow_html=True
)

st.divider()

# --------------------------------------------------
# SWIGGY OVERVIEW
# --------------------------------------------------

st.header("📊 Swiggy at a Glance")

if swiggy_df.empty:

    st.info("No Swiggy records were found in the dataset.")

else:

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Orders",
        f"{len(swiggy_df):,}"
    )

    col2.metric(
        "Average Order Value",
        f"₹{swiggy_df['food_subtotal'].mean():,.0f}"
    )

    col3.metric(
        "Average Delivery Time",
        f"{swiggy_df['delivery_minutes'].mean():.1f} min"
    )

    col4.metric(
        "Average Customer Rating",
        f"{swiggy_df['rating'].mean():.2f} / 5"
    )

st.divider()

# --------------------------------------------------
# FOOD CATEGORY ANALYSIS
# --------------------------------------------------

st.header("🍕 Food Category Trends")

if not swiggy_df.empty:

    category_counts = (
        swiggy_df["food_category"]
        .value_counts()
        .rename_axis("Food Category")
        .reset_index(name="Orders")
    )

    left, right = st.columns([1.5, 1])

    with left:

        st.subheader("Orders by Food Category")

        fig, ax = plt.subplots(figsize=(8, 5))

        sns.barplot(
            data=category_counts,
            x="Orders",
            y="Food Category",
            color=COLORS["accent"],
            ax=ax
        )

        ax.set_xlabel("Number of Orders")
        ax.set_ylabel("Food Category")

        style_chart(fig, ax)

        st.pyplot(fig)
        plt.close(fig)

    with right:

        st.subheader("Category Summary")

        st.dataframe(
            category_counts,
            use_container_width=True,
            hide_index=True
        )

        if not category_counts.empty:

            st.metric(
                "Most Ordered Category",
                category_counts.iloc[0]["Food Category"]
            )

st.divider()

# --------------------------------------------------
# DELIVERY PERFORMANCE
# --------------------------------------------------

st.header("🚚 Delivery Performance")

if not swiggy_df.empty:

    left, right = st.columns(2)

    with left:

        st.subheader("Delivery Time Distribution")

        fig, ax = plt.subplots(figsize=(7, 4))

        sns.histplot(
            data=swiggy_df,
            x="delivery_minutes",
            bins=15,
            color=COLORS["accent"],
            ax=ax
        )

        ax.set_xlabel("Delivery Time (Minutes)")
        ax.set_ylabel("Number of Orders")

        style_chart(fig, ax)

        st.pyplot(fig)
        plt.close(fig)

    with right:

        st.subheader("Delivery Time by City")

        city_delivery = (
            swiggy_df.groupby("city")["delivery_minutes"]
            .mean()
            .reset_index()
            .sort_values("delivery_minutes")
        )

        fig, ax = plt.subplots(figsize=(7, 4))

        sns.barplot(
            data=city_delivery,
            x="delivery_minutes",
            y="city",
            color=COLORS["accent"],
            ax=ax
        )

        ax.set_xlabel("Average Delivery Time (Minutes)")
        ax.set_ylabel("City")

        style_chart(fig, ax)

        st.pyplot(fig)
        plt.close(fig)

    st.caption(
        "Delivery metrics describe the simulated sample dataset only."
    )

st.divider()

# --------------------------------------------------
# CUSTOMER RATINGS
# --------------------------------------------------

st.header("⭐ Customer Ratings")

if not swiggy_df.empty:

    left, right = st.columns(2)

    with left:

        st.subheader("Rating Distribution")

        fig, ax = plt.subplots(figsize=(7, 4))

        sns.countplot(
            data=swiggy_df,
            x="rating",
            color=COLORS["accent"],
            ax=ax
        )

        ax.set_xlabel("Customer Rating")
        ax.set_ylabel("Number of Orders")

        style_chart(fig, ax)

        st.pyplot(fig)
        plt.close(fig)

    with right:

        st.subheader("Rating Summary")

        rating_counts = (
            swiggy_df["rating"]
            .value_counts()
            .sort_index()
            .rename_axis("Rating")
            .reset_index(name="Orders")
        )

        st.dataframe(
            rating_counts,
            use_container_width=True,
            hide_index=True
        )

st.divider()

# --------------------------------------------------
# ORDER DATA
# --------------------------------------------------

st.header("📋 Explore Swiggy Orders")

st.caption(
    "Inspect the simulated Swiggy records or download them "
    "for further analysis."
)

if not swiggy_df.empty:

    st.dataframe(
        swiggy_df,
        use_container_width=True,
        hide_index=True
    )

    st.download_button(
        label="⬇️ Download Swiggy Data",
        data=swiggy_df.to_csv(index=False).encode("utf-8"),
        file_name="swiggy_orders_demo.csv",
        mime="text/csv"
    )

# --------------------------------------------------
# FINAL DATA NOTICE
# --------------------------------------------------

st.markdown(
    """
    <div class="custom-notice">
        <strong>📌 Data Transparency</strong>
        <p>
        All findings on this page are based on simulated teaching data.
        They should not be interpreted as actual Swiggy customer or
        company performance.
        </p>
    </div>
    """,
    unsafe_allow_html=True
)

# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "Swiggy Analysis | Food Delivery Analytics Project"
)
