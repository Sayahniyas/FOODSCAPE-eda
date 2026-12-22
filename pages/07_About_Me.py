
import streamlit as st

from theme import apply_theme

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="About Me | FOODSCAPE",
    page_icon="👩‍💻",
    layout="wide"
)

apply_theme()

# --------------------------------------------------
# THEME COLOURS
# --------------------------------------------------

is_dark = st.session_state.get("site_theme", "Light") == "Dark"

if is_dark:
    text = "#F4EEE3"
    muted = "#B8B0A2"
    accent = "#D99B35"
    red = "#E97858"
    surface = "#242522"
    border = "#3C3A34"
else:
    text = "#302D27"
    muted = "#756E62"
    accent = "#C68B25"
    red = "#C64A32"
    surface = "#FFFFFF"
    border = "#F0E3C9"

# --------------------------------------------------
# PAGE HEADER
# --------------------------------------------------

st.caption("FOODSCAPE  /  THE PEOPLE BEHIND THE DATA")

st.title("👩‍💻 About Me")

st.markdown(
    "A little introduction to the person behind this project."
)

st.divider()

# --------------------------------------------------
# INTRODUCTION
# --------------------------------------------------

st.caption("HELLO THERE!")

st.header("Curious mind. Creative learner.")

st.markdown(
    """
    I'm a student exploring the world of Python,
    Data Science and technology.

    I enjoy learning new concepts, experimenting with ideas
    and turning what I learn into practical projects.

    This website is part of our group project, where we explore
    food delivery platforms through data and discover how
    analysis can help people make more informed decisions.
    """
)

st.write("")
st.divider()

# --------------------------------------------------
# INTERESTS
# --------------------------------------------------

st.caption("01 / WHAT INSPIRES ME")

st.header("✨ My Interests")

st.write(
    "Some of the subjects and areas that inspire me to keep learning."
)

interests = [
    ("🐍", "Python Programming", "Writing code and solving problems."),
    ("📊", "Data Science", "Finding patterns and insights in data."),
    ("📈", "Data Visualisation", "Turning information into visuals."),
    ("💻", "Web Development", "Building useful digital experiences."),
    ("🤖", "Technology", "Exploring new tools and ideas."),
    ("🔍", "Exploratory Data Analysis", "Understanding data before drawing conclusions.")
]

for start in range(0, len(interests), 3):
    columns = st.columns(3)

    for column, item in zip(columns, interests[start:start + 3]):
        emoji, title, description = item

        with column:
            with st.container(border=True):
                st.markdown(f"## {emoji}")
                st.subheader(title)
                st.caption(description)

st.write("")
st.divider()

# --------------------------------------------------
# TECHNOLOGIES
# --------------------------------------------------

st.caption("02 / MY LEARNING JOURNEY")

st.header("🛠️ Technologies I'm Learning")

st.write(
    "Tools and technologies I'm exploring through coursework and projects."
)

technologies = [
    "Python",
    "Pandas",
    "NumPy",
    "Matplotlib",
    "Seaborn",
    "Streamlit",
    "Git",
    "GitHub"
]

columns = st.columns(4)

for index, technology in enumerate(technologies):
    with columns[index % 4]:
        with st.container(border=True):
            st.markdown(f"**{technology}**")

st.write("")
st.divider()

# --------------------------------------------------
# FIND ME ONLINE
# --------------------------------------------------

st.caption("03 / LET'S CONNECT")

st.header("🔗 Find Me Online")

st.write(
    "Connect with me and follow my learning journey."
)

github_col, linkedin_col = st.columns(2)

with github_col:
    with st.container(border=True):
        st.subheader("🐙 GitHub")
        st.write("Explore my projects and coding journey.")

        st.link_button(
            "Visit GitHub",
            "https://github.com/",
            use_container_width=True
        )

with linkedin_col:
    with st.container(border=True):
        st.subheader("💼 LinkedIn")
        st.write("Connect and explore my professional profile.")

        st.link_button(
            "Visit LinkedIn",
            "https://www.linkedin.com/",
            use_container_width=True
        )

st.write("")
st.divider()

# --------------------------------------------------
# CLOSING
# --------------------------------------------------

with st.container(border=True):
    st.markdown(
        "<h2 style='text-align:center;'>Learning, experimenting and building.</h2>",
        unsafe_allow_html=True
    )

    st.markdown(
        "<p style='text-align:center;'>One project at a time. 🚀</p>",
        unsafe_allow_html=True
    )

st.write("")

st.caption(
    "FOODSCAPE · SWIGGY VS ZOMATO · A STUDENT-LED EDA PROJECT"
)
