
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

from theme import apply_theme

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Swiggy vs Zomato | Comparison",
    page_icon="⚖️",
    layout="wide"
)

apply_theme()

# --------------------------------------------------
# THEME COLOURS
# --------------------------------------------------

is_dark = st.session_state.get("site_theme", "Light") == "Dark"

background = "#242522" if is_dark else "#FFFFFF"
text_color = "#F4EEE3" if is_dark else "#302D27"
muted_color = "#B8B0A2" if is_dark else "#756E62"
grid_color = "#49463E" if is_dark else "#E9E0D0"

swiggy_color = "#FC8019"
zomato_color = "#CB202D"

plt.rcParams.update({
    "figure.facecolor": background,
    "axes.facecolor": background,
    "axes.edgecolor": grid_color,
    "axes.labelcolor": text_color,
    "xtick.color": text_color,
    "ytick.color": text_color,
    "text.color": text_color,
    "grid.color": grid_color
})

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

df["platform"] = df["platform"].str.strip()

df = df[
    df["platform"].str.lower().isin(["swiggy", "zomato"])
].copy()

# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.title("⚖️ Swiggy vs Zomato")
st.caption(
    "Two food delivery platforms, compared through ordering "
    "patterns, delivery performance and customer ratings."
)

st.markdown("---")

st.warning(
    "DEMO DATA: This page uses simulated order records. "
    "The results are for demonstrating the analysis and do not "
    "represent actual Swiggy or Zomato performance."
)

# --------------------------------------------------
# PLATFORM SUMMARY
# --------------------------------------------------

st.header("📊 Platform Overview")

comparison = df.groupby("platform").agg(
    Total_Orders=("order_id", "count"),
    Average_Delivery=("delivery_minutes", "mean"),
    Average_Rating=("rating", "mean"),
    Average_Food_Subtotal=("food_subtotal", "mean"),
    Average_Discount=("discount", "mean")
).reset_index()

comparison["platform"] = (
    comparison["platform"].str.title()
)

swiggy_rows = comparison[
    comparison["platform"] == "Swiggy"
]

zomato_rows = comparison[
    comparison["platform"] == "Zomato"
]

if swiggy_rows.empty or zomato_rows.empty:
    st.error("Both Swiggy and Zomato must be present in the dataset.")
    st.stop()

swiggy = swiggy_rows.iloc[0]
zomato = zomato_rows.iloc[0]

col1, col2 = st.columns(2)

with col1:
    st.subheader("🧡 Swiggy")

    st.metric(
        "Total Orders",
        f"{int(swiggy['Total_Orders']):,}"
    )

    st.metric(
        "Average Delivery",
        f"{swiggy['Average_Delivery']:.1f} min"
    )

    st.metric(
        "Average Rating",
        f"{swiggy['Average_Rating']:.2f} / 5"
    )

with col2:
    st.subheader("🍅 Zomato")

    st.metric(
        "Total Orders",
        f"{int(zomato['Total_Orders']):,}"
    )

    st.metric(
        "Average Delivery",
        f"{zomato['Average_Delivery']:.1f} min"
    )

    st.metric(
        "Average Rating",
        f"{zomato['Average_Rating']:.2f} / 5"
    )

st.markdown("---")

# --------------------------------------------------
# PERFORMANCE COMPARISON
# --------------------------------------------------

st.header("📈 Performance Comparison")

chart_data = comparison.set_index("platform")

platform_palette = {
    "Swiggy": swiggy_color,
    "Zomato": zomato_color
}

def make_comparison_chart(column, title, ylabel):
    fig, ax = plt.subplots(figsize=(8, 4))

    values = chart_data[column]

    bars = ax.bar(
        values.index,
        values.values,
        color=[
            platform_palette.get(platform, "#D99B35")
            for platform in values.index
        ],
        width=0.5
    )

    ax.set_title(title, fontsize=14, fontweight="bold", pad=15)
    ax.set_ylabel(ylabel)
    ax.grid(axis="y", alpha=0.2)
    ax.set_axisbelow(True)

    for bar in bars:
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height(),
            f"{bar.get_height():.1f}",
            ha="center",
            va="bottom",
            fontsize=10
        )

    sns.despine(ax=ax)
    fig.tight_layout()
    st.pyplot(fig)
    plt.close(fig)


chart_col1, chart_col2 = st.columns(2)

with chart_col1:
    make_comparison_chart(
        "Average_Delivery",
        "Average Delivery Time",
        "Minutes"
    )

with chart_col2:
    make_comparison_chart(
        "Average_Rating",
        "Average Customer Rating",
        "Rating out of 5"
    )

chart_col3, chart_col4 = st.columns(2)

with chart_col3:
    make_comparison_chart(
        "Total_Orders",
        "Total Orders",
        "Number of orders"
    )

with chart_col4:
    make_comparison_chart(
        "Average_Food_Subtotal",
        "Average Food Subtotal",
        "Amount"
    )

st.markdown("---")

# --------------------------------------------------
# FOOD CATEGORY PREFERENCES
# --------------------------------------------------

st.header("🍕 Food Category Preferences")

food_comparison = pd.crosstab(
    df["food_category"],
    df["platform"]
)

food_comparison = food_comparison.reindex(
    columns=[
        column for column in ["Swiggy", "Zomato"]
        if column in food_comparison.columns
    ]
)

fig, ax = plt.subplots(figsize=(11, 5))

food_comparison.plot(
    kind="bar",
    ax=ax,
    color=[
        platform_palette.get(platform, "#D99B35")
        for platform in food_comparison.columns
    ],
    width=0.75
)

ax.set_title(
    "Orders by Food Category",
    fontsize=14,
    fontweight="bold",
    pad=15
)

ax.set_xlabel("Food Category")
ax.set_ylabel("Number of Orders")
ax.tick_params(axis="x", rotation=30)
ax.grid(axis="y", alpha=0.2)
ax.set_axisbelow(True)
ax.legend(title="Platform")

sns.despine(ax=ax)
fig.tight_layout()

st.pyplot(fig)
plt.close(fig)

st.caption(
    "This chart compares the number of simulated orders "
    "in each food category."
)

st.markdown("---")

# --------------------------------------------------
# DELIVERY TIME DISTRIBUTION
# --------------------------------------------------

st.header("🚚 Delivery Time Distribution")

fig, ax = plt.subplots(figsize=(10, 5))

sns.histplot(
    data=df,
    x="delivery_minutes",
    hue="platform",
    palette=platform_palette,
    bins=20,
    kde=True,
    alpha=0.35,
    ax=ax
)

ax.set_title(
    "Distribution of Delivery Times",
    fontsize=14,
    fontweight="bold",
    pad=15
)

ax.set_xlabel("Delivery Time (minutes)")
ax.set_ylabel("Number of Orders")
ax.grid(axis="y", alpha=0.2)
ax.set_axisbelow(True)

sns.despine(ax=ax)
fig.tight_layout()

st.pyplot(fig)
plt.close(fig)

st.markdown("---")

# --------------------------------------------------
# CUSTOMER RATINGS
# --------------------------------------------------

st.header("⭐ Customer Rating Comparison")

rating_comparison = pd.crosstab(
    df["rating"],
    df["platform"]
)

st.bar_chart(rating_comparison)

st.markdown("---")

# --------------------------------------------------
# COMPARISON SUMMARY
# --------------------------------------------------

st.header("🏆 Dataset Comparison Summary")

faster = (
    "Swiggy"
    if swiggy["Average_Delivery"] < zomato["Average_Delivery"]
    else "Zomato"
)

higher_rating = (
    "Swiggy"
    if swiggy["Average_Rating"] > zomato["Average_Rating"]
    else "Zomato"
)

more_orders = (
    "Swiggy"
    if swiggy["Total_Orders"] > zomato["Total_Orders"]
    else "Zomato"
)

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Faster Average Delivery", faster)

with col2:
    st.metric("Higher Average Rating", higher_rating)

with col3:
    st.metric("More Orders", more_orders)

st.info(
    "These labels describe only the simulated dataset. "
    "They should not be interpreted as real-world platform rankings."
)

# --------------------------------------------------
# FULL COMPARISON TABLE
# --------------------------------------------------

st.markdown("---")

st.header("📋 Detailed Comparison Table")

st.dataframe(
    comparison.round(2),
    use_container_width=True,
    hide_index=True
)

st.download_button(
    label="📥 Download Comparison Data",
    data=comparison.to_csv(index=False),
    file_name="platform_comparison.csv",
    mime="text/csv"
)
