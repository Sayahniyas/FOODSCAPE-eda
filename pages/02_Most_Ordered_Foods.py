
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Most Ordered Foods | Swiggy vs Zomato",
    page_icon="🍕",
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
    chart_palette = ["#D99B35", "#C65B48", "#A77B55"]
else:
    chart_bg = "#FFFFFF"
    chart_text = "#302D27"
    grid_colour = "#E9DEC9"
    chart_palette = ["#D94A39", "#F5C542", "#8B5E3C"]

sns.set_theme(style="whitegrid", palette=chart_palette)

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

DATA_PATH = Path(__file__).parent.parent / "data" / "sample_simulated_orders.csv"

@st.cache_data
def load_data():
    return pd.read_csv(DATA_PATH, parse_dates=["order_date"])

df = load_data()

# --------------------------------------------------
# PAGE HEADER
# --------------------------------------------------

st.title("🍕 Most Ordered Foods")
st.subheader("Discover food preferences and ordering patterns")

st.caption(
    "Explore popular food categories and compare ordering behaviour "
    "across food delivery platforms."
)

st.warning(
    "DEMO ONLY: This page uses SIMULATED data. "
    "It does not represent actual Swiggy or Zomato food rankings."
)

st.divider()

# --------------------------------------------------
# FILTERS
# --------------------------------------------------

st.header("🔎 Explore Food Categories")

with st.expander("Filter your results", expanded=False):

    col1, col2 = st.columns(2)

    with col1:
        platforms = ["All"] + sorted(
            df["platform"].dropna().unique().tolist()
        )

        selected_platform = st.selectbox(
            "Choose platform",
            platforms
        )

    with col2:
        categories = ["All"] + sorted(
            df["food_category"].dropna().unique().tolist()
        )

        selected_food_category = st.selectbox(
            "Choose food category",
            categories
        )

# --------------------------------------------------
# FILTER DATA
# --------------------------------------------------

filtered_df = df.copy()

if selected_platform != "All":
    filtered_df = filtered_df[
        filtered_df["platform"] == selected_platform
    ]

if selected_food_category != "All":
    filtered_df = filtered_df[
        filtered_df["food_category"] == selected_food_category
    ]

if filtered_df.empty:
    st.info("No orders match your selected filters.")
    st.stop()

st.caption(f"Showing {len(filtered_df):,} simulated orders.")

# --------------------------------------------------
# SUMMARY METRICS
# --------------------------------------------------

st.header("📊 Food Ordering Overview")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Total Orders",
    f"{len(filtered_df):,}"
)

col2.metric(
    "Food Categories",
    filtered_df["food_category"].nunique()
)

col3.metric(
    "Average Food Subtotal",
    f"₹{filtered_df['food_subtotal'].mean():,.0f}"
)

st.divider()

# --------------------------------------------------
# FOOD CATEGORY ANALYSIS
# --------------------------------------------------

st.header("🍽️ Food Category Popularity")

food_category_counts = (
    filtered_df["food_category"]
    .value_counts()
    .rename_axis("Food Category")
    .reset_index(name="Number of Orders")
)

left, right = st.columns([1.6, 1])

with left:
    st.subheader("Orders by Food Category")

    fig, ax = plt.subplots(figsize=(8, 5))

    sns.barplot(
        data=food_category_counts,
        x="Number of Orders",
        y="Food Category",
        color=chart_palette[0],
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
        food_category_counts,
        use_container_width=True,
        hide_index=True
    )

    st.metric(
        "Most Ordered Category",
        food_category_counts.iloc[0]["Food Category"]
    )

    st.metric(
        "Orders in Top Category",
        f"{food_category_counts.iloc[0]['Number of Orders']:,}"
    )

st.divider()

# --------------------------------------------------
# PLATFORM BREAKDOWN
# --------------------------------------------------

st.header("⚖️ Food Category by Platform")

platform_category = (
    filtered_df.groupby(["food_category", "platform"])
    .size()
    .reset_index(name="Orders")
)

fig, ax = plt.subplots(figsize=(10, 5))

sns.barplot(
    data=platform_category,
    x="food_category",
    y="Orders",
    hue="platform",
    palette=chart_palette[:2],
    ax=ax
)

ax.set_xlabel("Food Category")
ax.set_ylabel("Number of Orders")
ax.tick_params(axis="x", rotation=25)

style_chart(fig, ax)

legend = ax.get_legend()

if legend:
    legend.get_frame().set_facecolor(chart_bg)

    for label in legend.get_texts():
        label.set_color(chart_text)

st.pyplot(fig)
plt.close(fig)

st.divider()

# --------------------------------------------------
# DOWNLOAD DATA
# --------------------------------------------------

st.header("📥 Download Food Category Data")

st.download_button(
    label="Download Food Category Summary",
    data=food_category_counts.to_csv(index=False).encode("utf-8"),
    file_name="food_category_summary.csv",
    mime="text/csv"
)

st.info(
    "All findings on this page describe the simulated teaching dataset "
    "and should not be interpreted as actual platform rankings."
)
