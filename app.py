
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Swiggy vs Zomato | EDA",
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
# CUSTOM CHART STYLING
# --------------------------------------------------

def style_chart(fig, ax):
    fig.patch.set_facecolor(chart_bg)
    ax.set_facecolor(chart_bg)

    ax.tick_params(colors=chart_text)
    ax.xaxis.label.set_color(chart_text)
    ax.yaxis.label.set_color(chart_text)
    ax.title.set_color(chart_text)

    for spine in ax.spines.values():
        spine.set_color(grid_colour)

    ax.grid(color=grid_colour, alpha=0.5)
    ax.set_axisbelow(True)

# --------------------------------------------------
# DATA
# --------------------------------------------------

DATA_PATH = Path(__file__).parent / "data" / "sample_simulated_orders.csv"


@st.cache_data
def load_data():
    return pd.read_csv(DATA_PATH, parse_dates=["order_date"])


df = load_data()

# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.title("🍽️ Swiggy vs Zomato")
st.subheader("A Comparative Food Delivery Analytics Dashboard")

st.warning(
    "DEMO ONLY: This dashboard currently uses SIMULATED data. "
    "It does not represent actual Swiggy or Zomato customer "
    "or company performance."
)

# --------------------------------------------------
# SIDEBAR FILTERS
# --------------------------------------------------

all_platforms = ["Swiggy", "Zomato"]
all_cities = sorted(df["city"].dropna().unique().tolist())
all_categories = sorted(df["food_category"].dropna().unique().tolist())


def reset_filters():
    st.session_state["platform_filter"] = all_platforms
    st.session_state["city_filter"] = all_cities
    st.session_state["category_filter"] = all_categories


st.sidebar.title("🍴 Food Analytics")

with st.sidebar.expander("🔎 Explore the Data", expanded=False):

    platforms = st.multiselect(
        "Platform",
        all_platforms,
        default=all_platforms,
        key="platform_filter"
    )

    cities = st.multiselect(
        "City",
        all_cities,
        default=all_cities,
        key="city_filter"
    )

    categories = st.multiselect(
        "Food category",
        all_categories,
        default=all_categories,
        key="category_filter"
    )

    st.button(
        "↺ Reset filters",
        on_click=reset_filters,
        use_container_width=True
    )

# --------------------------------------------------
# FILTER DATA
# --------------------------------------------------

filtered = df[
    df["platform"].isin(platforms)
    & df["city"].isin(cities)
    & df["food_category"].isin(categories)
]

if filtered.empty:
    st.info(
        "No orders match these filters. "
        "Please select at least one platform, city and food category."
    )
    st.stop()

st.caption(f"Showing {len(filtered):,} simulated orders.")

# --------------------------------------------------
# KEY METRICS
# --------------------------------------------------

st.header("📊 Dashboard Overview")

a, b, c, d = st.columns(4)

a.metric(
    "Total Orders",
    f"{len(filtered):,}"
)

b.metric(
    "Average Food Subtotal",
    f"₹{filtered['food_subtotal'].mean():,.0f}"
)

c.metric(
    "Average Delivery Time",
    f"{filtered['delivery_minutes'].mean():.1f} min"
)

d.metric(
    "Average Customer Rating",
    f"{filtered['rating'].mean():.2f} / 5"
)

st.divider()

# --------------------------------------------------
# 1. PLATFORM COMPARISON
# --------------------------------------------------

st.header("1. ⚖️ Platform Comparison")

summary = filtered.groupby("platform").agg(
    Orders=("order_id", "count"),
    Average_Food_Subtotal=("food_subtotal", "mean"),
    Average_Delivery_Minutes=("delivery_minutes", "mean"),
    Average_Rating=("rating", "mean"),
    Cancellation_Rate=("cancelled", "mean")
).reset_index()

summary["Cancellation_Rate"] *= 100

st.dataframe(
    summary.round(2),
    use_container_width=True,
    hide_index=True
)

left, right = st.columns(2)

with left:
    st.subheader("🚚 Average Delivery Time")

    fig, ax = plt.subplots(figsize=(6, 4))

    sns.barplot(
        data=filtered,
        x="platform",
        y="delivery_minutes",
        errorbar=None,
        palette=chart_palette[:2],
        ax=ax
    )

    ax.set_ylabel("Delivery time (minutes)")
    ax.set_xlabel("Platform")
    style_chart(fig, ax)

    st.pyplot(fig)
    plt.close(fig)

with right:
    st.subheader("⭐ Average Customer Rating")

    fig, ax = plt.subplots(figsize=(6, 4))

    sns.barplot(
        data=filtered,
        x="platform",
        y="rating",
        errorbar=None,
        palette=chart_palette[:2],
        ax=ax
    )

    ax.set_ylabel("Rating")
    ax.set_xlabel("Platform")
    ax.set_ylim(0, 5)
    style_chart(fig, ax)

    st.pyplot(fig)
    plt.close(fig)

st.divider()

# --------------------------------------------------
# 2. CUSTOMER AND ORDERING BEHAVIOUR
# --------------------------------------------------

st.header("2. 🍕 Customer and Ordering Behaviour")

left, right = st.columns(2)

with left:
    st.subheader("Most Popular Food Categories")

    category_counts = (
        filtered["food_category"]
        .value_counts()
        .rename_axis("Food Category")
        .reset_index(name="Orders")
    )

    fig, ax = plt.subplots(figsize=(7, 4))

    sns.barplot(
        data=category_counts,
        x="Orders",
        y="Food Category",
        color=chart_palette[0],
        ax=ax
    )

    ax.set_xlabel("Number of Orders")
    style_chart(fig, ax)

    st.pyplot(fig)
    plt.close(fig)

with right:
    st.subheader("Orders by Hour")

    hourly = (
        filtered.groupby(["order_hour", "platform"])
        .size()
        .reset_index(name="Orders")
    )

    fig, ax = plt.subplots(figsize=(7, 4))

    sns.lineplot(
        data=hourly,
        x="order_hour",
        y="Orders",
        hue="platform",
        palette=chart_palette[:2],
        marker="o",
        ax=ax
    )

    ax.set_xlabel("Hour of Day")
    ax.set_ylabel("Number of Orders")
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
# 3. PRICING AND PAYMENT
# --------------------------------------------------

st.header("3. 💰 Pricing and Payment")

left, right = st.columns(2)

with left:
    st.subheader("Average Discount by Platform")

    fig, ax = plt.subplots(figsize=(6, 4))

    sns.barplot(
        data=filtered,
        x="platform",
        y="discount",
        errorbar=None,
        palette=chart_palette[:2],
        ax=ax
    )

    ax.set_ylabel("Discount (₹)")
    ax.set_xlabel("Platform")
    style_chart(fig, ax)

    st.pyplot(fig)
    plt.close(fig)

with right:
    st.subheader("Payment Method Distribution")

    pay = (
        filtered.groupby(["platform", "payment_method"])
        .size()
        .reset_index(name="Orders")
    )

    fig, ax = plt.subplots(figsize=(7, 4))

    sns.barplot(
        data=pay,
        x="payment_method",
        y="Orders",
        hue="platform",
        palette=chart_palette[:2],
        ax=ax
    )

    ax.set_xlabel("Payment Method")
    ax.set_ylabel("Number of Orders")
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
# 4. DATA TABLE
# --------------------------------------------------

st.header("4. 📋 Explore Order Records")

st.caption(
    "Inspect the filtered sample records or download them for further analysis."
)

st.dataframe(
    filtered.head(100),
    use_container_width=True,
    hide_index=True
)

st.download_button(
    label="⬇️ Download Filtered Data (CSV)",
    data=filtered.to_csv(index=False).encode("utf-8"),
    file_name="filtered_orders_demo.csv",
    mime="text/csv"
)

# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.info(
    "This dashboard currently uses simulated data. "
    "Real datasets will be added only after their sources, "
    "collection dates, licences and limitations are documented."
)
