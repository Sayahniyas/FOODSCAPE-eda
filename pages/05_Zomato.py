
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Zomato Analysis | Swiggy vs Zomato",
    page_icon="🍅",
    layout="wide"
)

from theme import apply_theme

apply_theme()

# --------------------------------------------------
# THEME COLOURS
# --------------------------------------------------

is_dark = st.session_state.get("site_theme", "Light") == "Dark"

if is_dark:
    chart_bg = "#242522"
    chart_text = "#F4EEE3"
    grid_colour = "#48463F"
    accent = "#D96B63"
    secondary = "#D99B35"
else:
    chart_bg = "#FFFFFF"
    chart_text = "#302D27"
    grid_colour = "#E9DEC9"
    accent = "#CB202D"
    secondary = "#E9AE35"

# --------------------------------------------------
# CHART STYLING
# --------------------------------------------------

def style_chart(fig, ax):
    fig.patch.set_facecolor(chart_bg)
    ax.set_facecolor(chart_bg)

    ax.tick_params(colors=chart_text)
    ax.xaxis.label.set_color(chart_text)
    ax.yaxis.label.set_color(chart_text)

    for spine in ax.spines.values():
        spine.set_color(grid_colour)

    ax.grid(color=grid_colour, alpha=0.5)
    ax.set_axisbelow(True)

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
    return pd.read_csv(DATA_PATH, parse_dates=["order_date"])

df = load_data()

# Select Zomato records
zomato_df = df[
    df["platform"].str.lower() == "zomato"
].copy()

# --------------------------------------------------
# PAGE HEADER
# --------------------------------------------------

st.title("🍅 Zomato Analysis")
st.subheader("Explore ordering patterns and platform performance")

st.caption(
    "A closer look at food orders, delivery performance "
    "and customer ratings in the Zomato sample."
)

st.warning(
    "DEMO ONLY: This page uses SIMULATED data. "
    "It does not represent actual Zomato performance."
)

st.divider()

# --------------------------------------------------
# ZOMATO OVERVIEW
# --------------------------------------------------

st.header("📊 Zomato at a Glance")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Orders",
    f"{len(zomato_df):,}"
)

col2.metric(
    "Average Order Value",
    f"₹{zomato_df['food_subtotal'].mean():,.0f}"
)

col3.metric(
    "Average Delivery Time",
    f"{zomato_df['delivery_minutes'].mean():.1f} min"
)

col4.metric(
    "Average Customer Rating",
    f"{zomato_df['rating'].mean():.2f} / 5"
)

st.divider()

# --------------------------------------------------
# FOOD CATEGORY ANALYSIS
# --------------------------------------------------

st.header("🍕 Food Category Trends")

category_counts = (
    zomato_df["food_category"]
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
        color=accent,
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

left, right = st.columns(2)

with left:

    st.subheader("Delivery Time Distribution")

    fig, ax = plt.subplots(figsize=(7, 4))

    sns.histplot(
        data=zomato_df,
        x="delivery_minutes",
        bins=15,
        color=accent,
        ax=ax
    )

    ax.set_xlabel("Delivery Time (Minutes)")
    ax.set_ylabel("Number of Orders")

    style_chart(fig, ax)

    st.pyplot(fig)
    plt.close(fig)

with right:

    st.subheader("Average Delivery Time by Food Category")

    delivery_by_category = (
        zomato_df.groupby("food_category")["delivery_minutes"]
        .mean()
        .reset_index()
        .sort_values("delivery_minutes")
    )

    fig, ax = plt.subplots(figsize=(7, 4))

    sns.barplot(
        data=delivery_by_category,
        x="delivery_minutes",
        y="food_category",
        color=accent,
        ax=ax
    )

    ax.set_xlabel("Average Delivery Time (Minutes)")
    ax.set_ylabel("Food Category")

    style_chart(fig, ax)

    st.pyplot(fig)
    plt.close(fig)

st.divider()

# --------------------------------------------------
# CUSTOMER RATINGS
# --------------------------------------------------

st.header("⭐ Customer Ratings")

left, right = st.columns(2)

with left:

    st.subheader("Rating Distribution")

    fig, ax = plt.subplots(figsize=(7, 4))

    sns.countplot(
        data=zomato_df,
        x="rating",
        color=accent,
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
        zomato_df["rating"]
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

    st.metric(
        "Average Rating",
        f"{zomato_df['rating'].mean():.2f} / 5"
    )

st.divider()

# --------------------------------------------------
# ORDER DATA
# --------------------------------------------------

st.header("📋 Explore Zomato Orders")

st.caption(
    "Inspect the simulated Zomato records or download them for further analysis."
)

st.dataframe(
    zomato_df,
    use_container_width=True,
    hide_index=True
)

st.download_button(
    label="⬇️ Download Zomato Data",
    data=zomato_df.to_csv(index=False).encode("utf-8"),
    file_name="zomato_orders_demo.csv",
    mime="text/csv"
)

st.divider()

# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.info(
    "All findings on this page are based on simulated teaching data. "
    "They should not be interpreted as actual Zomato customer or "
    "company performance."
)

st.caption("Zomato Analysis | Food Delivery Analytics Project")
