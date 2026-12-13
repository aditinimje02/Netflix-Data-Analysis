
import streamlit as st
import pandas as pd
import plotly.express as px

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Netflix Data Analysis",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- LOAD DATA ----------------
@st.cache_data
def load_data():
    df = pd.read_csv("netflix_titles.csv", compression="zip")
    df["date_added"] = pd.to_datetime(df["date_added"], errors="coerce")
    df["release_year"] = pd.to_numeric(df["release_year"], errors="coerce")
    df["country"] = df["country"].fillna("Unknown")
    df["listed_in"] = df["listed_in"].fillna("Unknown")
    df["rating"] = df["rating"].fillna("Not Rated")
    df["type"] = df["type"].fillna("Unknown")
    return df

df = load_data()

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>

/* Main background */
.stApp {
    background-color: #101010;
    color: #FFFFFF;
}

/* Remove white header strip */
[data-testid="stHeader"] {
    background-color: #101010 !important;
}

[data-testid="stToolbar"] {
    background-color: #101010 !important;
}

[data-testid="stDecoration"] {
    background-color: #E50914 !important;
}

/* Main content spacing */
.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

/* General text */
h1, h2, h3, h4, p, label {
    color: #F5F5F5 !important;
}

/* Dashboard title */
.main-title {
    color: #E50914;
    font-size: 36px;
    font-weight: 800;
    text-align: center;
    letter-spacing: 1px;
    margin-bottom: 5px;
}

.subtitle {
    color: #CCCCCC;
    text-align: center;
    font-size: 14px;
    margin-bottom: 25px;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #191919;
    border-right: 2px solid #E50914;
}

[data-testid="stSidebar"] > div:first-child {
    background-color: #191919;
}

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3,
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] span {
    color: #FFFFFF !important;
}

.sidebar-heading {
    color: #E50914 !important;
    font-size: 22px;
    font-weight: 800;
}

/* Sidebar dropdown */
[data-testid="stSidebar"] [data-baseweb="select"] > div {
    background-color: #303030 !important;
    border: 1px solid #E50914 !important;
    border-radius: 7px;
}

[data-testid="stSidebar"] [data-baseweb="select"] * {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
}

/* Dropdown options */
[data-baseweb="popover"],
[data-baseweb="menu"],
[role="listbox"] {
    background-color: #303030 !important;
}

[role="option"] {
    background-color: #303030 !important;
    color: #FFFFFF !important;
}

[role="option"]:hover {
    background-color: #E50914 !important;
    color: #FFFFFF !important;
}

/* KPI cards */
[data-testid="stMetric"] {
    background-color: #202020;
    border: 1px solid #A80B12;
    border-radius: 10px;
    padding: 17px 15px;
    min-height: 95px;
}

[data-testid="stMetricLabel"] {
    color: #DDDDDD !important;
    font-size: 14px !important;
}

[data-testid="stMetricValue"] {
    color: #FFFFFF !important;
    font-size: 29px !important;
    font-weight: 700 !important;
}

/* Graph containers */
[data-testid="stPlotlyChart"] {
    background-color: #202020;
    border: 1px solid #303030;
    border-radius: 9px;
    padding: 5px;
}

/* Section headings */
[data-testid="stVerticalBlock"] h2,
[data-testid="stVerticalBlock"] h3 {
    color: #FFFFFF !important;
}

/* Search box */
.stTextInput input {
    background-color: #292929 !important;
    color: #FFFFFF !important;
    border: 1px solid #E50914 !important;
    border-radius: 7px;
}

/* Download button */
.stDownloadButton button {
    background-color: #E50914 !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 7px;
    font-weight: 600;
}

.stDownloadButton button:hover {
    background-color: #B20710 !important;
    color: #FFFFFF !important;
}

/* Expander */
[data-testid="stExpander"] {
    background-color: #202020;
    border: 1px solid #444444;
    border-radius: 8px;
}

/* Dataframe */
[data-testid="stDataFrame"] {
    border: 1px solid #444444;
}

/* Divider */
hr {
    border-color: #444444 !important;
}

.footer {
    color: #AAAAAA;
    text-align: center;
    font-size: 13px;
    padding: 10px;
}

</style>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------
st.sidebar.markdown(
    '<p class="sidebar-heading">🎬 Netflix Filters</p>',
    unsafe_allow_html=True
)

st.sidebar.markdown("---")
st.sidebar.subheader("Content Type")

content_types = ["All"] + sorted(df["type"].dropna().unique().tolist())

selected_type = st.sidebar.selectbox(
    "Select Content Type",
    content_types
)

st.sidebar.subheader("Release Year")

years = sorted(
    df["release_year"].dropna().astype(int).unique(),
    reverse=True
)

selected_year = st.sidebar.selectbox(
    "Select Release Year",
    ["All"] + years
)

st.sidebar.markdown("---")
st.sidebar.subheader("About Dashboard")

st.sidebar.write(
    "Explore Netflix movies and TV shows using interactive charts and filters."
)

st.sidebar.markdown("---")
st.sidebar.caption("Built with Python, Pandas, Streamlit and Plotly")

# ---------------- FILTER DATA ----------------
filtered_df = df.copy()

if selected_type != "All":
    filtered_df = filtered_df[
        filtered_df["type"] == selected_type
    ]

if selected_year != "All":
    filtered_df = filtered_df[
        filtered_df["release_year"] == selected_year
    ]

# ---------------- DASHBOARD TITLE ----------------
st.markdown(
    '<div class="main-title">NETFLIX DATA ANALYSIS</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Explore Movies, TV Shows, Ratings and Content Trends</div>',
    unsafe_allow_html=True
)

# ---------------- KPI CARDS ----------------
total_titles = len(filtered_df)
total_movies = len(filtered_df[filtered_df["type"] == "Movie"])
total_shows = len(filtered_df[filtered_df["type"] == "TV Show"])
total_countries = df[df["country"] != "Unknown"]["country"].str.split(", ").explode().nunique()

c1, c2, c3, c4 = st.columns(4)

c1.metric("Total Titles", f"{total_titles:,}")
c2.metric("Movies", f"{total_movies:,}")
c3.metric("TV Shows", f"{total_shows:,}")
c4.metric("Countries", f"{total_countries:,}")

st.markdown("---")

# ---------------- CHART DESIGN ----------------
def style_chart(fig, height=280):
    fig.update_layout(
        template="plotly_dark",
        title_text="",
        height=height,
        paper_bgcolor="#202020",
        plot_bgcolor="#202020",
        font=dict(
            family="Arial",
            color="#FFFFFF",
            size=12
        ),
        margin=dict(
            l=30,
            r=20,
            t=30,
            b=35
        ),
        legend=dict(
            font=dict(color="#FFFFFF", size=11)
        ),
        hoverlabel=dict(
            bgcolor="#303030",
            font_color="#FFFFFF"
        )
    )

    fig.update_xaxes(
        title_font=dict(color="#FFFFFF"),
        tickfont=dict(color="#EEEEEE"),
        gridcolor="#444444",
        zerolinecolor="#555555"
    )

    fig.update_yaxes(
        title_font=dict(color="#FFFFFF"),
        tickfont=dict(color="#EEEEEE"),
        gridcolor="#444444",
        zerolinecolor="#555555"
    )

    return fig

# ---------------- CHART 1 & 2 ----------------
col1, col2 = st.columns(2, gap="medium")

with col1:
    st.subheader("🎥 Movies vs TV Shows")

    type_data = filtered_df["type"].value_counts().reset_index()
    type_data.columns = ["Type", "Count"]

    fig1 = px.pie(
        type_data,
        names="Type",
        values="Count",
        hole=0.55,
        color_discrete_sequence=["#E50914", "#777777"]
    )

    fig1.update_traces(
        textinfo="percent+label",
        textfont=dict(color="white", size=12),
        hovertemplate="%{label}: %{value:,}<extra></extra>"
    )

    st.plotly_chart(
        style_chart(fig1),
        use_container_width=True,
        config={"displayModeBar": False}
    )

with col2:
    st.subheader("🌍 Top 10 Countries")

    country_data = (
        filtered_df[filtered_df["country"] != "Unknown"]["country"]
        .str.split(", ")
        .explode()
        .value_counts()
        .head(10)
        .reset_index()
    )

    country_data.columns = ["Country", "Count"]

    fig2 = px.bar(
        country_data,
        x="Count",
        y="Country",
        orientation="h",
        color="Count",
        color_continuous_scale=["#650000", "#E50914"]
    )

    fig2.update_layout(coloraxis_showscale=False)
    fig2.update_yaxes(autorange="reversed")

    st.plotly_chart(
        style_chart(fig2),
        use_container_width=True,
        config={"displayModeBar": False}
    )

# ---------------- CHART 3 & 4 ----------------
col3, col4 = st.columns(2, gap="medium")

with col3:
    st.subheader("🎭 Top 10 Genres")

    genre_data = (
        filtered_df["listed_in"]
        .str.split(", ")
        .explode()
        .value_counts()
        .head(10)
        .reset_index()
    )

    genre_data.columns = ["Genre", "Count"]

    fig3 = px.bar(
        genre_data,
        x="Count",
        y="Genre",
        orientation="h",
        color="Count",
        color_continuous_scale=["#650000", "#E50914"]
    )

    fig3.update_layout(coloraxis_showscale=False)
    fig3.update_yaxes(autorange="reversed")

    st.plotly_chart(
        style_chart(fig3),
        use_container_width=True,
        config={"displayModeBar": False}
    )

with col4:
    st.subheader("📈 Content Release Trend")

    trend_data = (
        filtered_df.dropna(subset=["release_year"])
        .groupby("release_year")
        .size()
        .reset_index(name="Total Content")
    )

    fig4 = px.line(
        trend_data,
        x="release_year",
        y="Total Content",
        markers=True
    )

    fig4.update_traces(
        line=dict(color="#E50914", width=3),
        marker=dict(color="#E50914", size=6),
        hovertemplate="Year: %{x}<br>Titles: %{y}<extra></extra>"
    )

    st.plotly_chart(
        style_chart(fig4),
        use_container_width=True,
        config={"displayModeBar": False}
    )

# ---------------- CHART 5 & 6 ----------------
col5, col6 = st.columns(2, gap="medium")

with col5:
    st.subheader("⭐ Content Rating Distribution")

    rating_data = (
        filtered_df["rating"]
        .value_counts()
        .head(10)
        .reset_index()
    )

    rating_data.columns = ["Rating", "Count"]

    fig5 = px.bar(
        rating_data,
        x="Rating",
        y="Count",
        color="Count",
        color_continuous_scale=["#650000", "#E50914"]
    )

    fig5.update_layout(coloraxis_showscale=False)

    st.plotly_chart(
        style_chart(fig5),
        use_container_width=True,
        config={"displayModeBar": False}
    )

with col6:
    st.subheader("📅 Movies vs TV Shows by Year")

    year_type_data = (
        filtered_df.dropna(subset=["release_year"])
        .groupby(["release_year", "type"])
        .size()
        .reset_index(name="Count")
    )

    fig6 = px.bar(
        year_type_data,
        x="release_year",
        y="Count",
        color="type",
        barmode="group",
        color_discrete_sequence=["#E50914", "#888888"]
    )

    st.plotly_chart(
        style_chart(fig6),
        use_container_width=True,
        config={"displayModeBar": False}
    )

# ---------------- ADDITIONAL FEATURES ----------------
st.markdown("---")
st.header("✨ Additional Features")

st.subheader("🔎 Search Netflix Titles")

search_text = st.text_input(
    "Search for a movie or TV show",
    placeholder="Enter title name..."
)

if search_text:
    search_result = filtered_df[
        filtered_df["title"].str.contains(
            search_text,
            case=False,
            na=False
        )
    ]

    if not search_result.empty:
        st.success(f"{len(search_result)} matching title(s) found")

        st.dataframe(
            search_result[
                ["title", "type", "release_year", "rating", "country", "listed_in"]
            ],
            use_container_width=True,
            hide_index=True
        )
    else:
        st.warning("No matching titles found.")

# ---------------- DATASET PREVIEW ----------------
st.subheader("📊 Dataset Preview")

with st.expander("View Netflix Dataset"):
    st.write(f"Total records: {len(filtered_df):,}")

    st.dataframe(
        filtered_df,
        use_container_width=True,
        hide_index=True
    )

# ---------------- DOWNLOAD ----------------
st.markdown("### Download Data")

csv_data = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="⬇️ Download Filtered Dataset",
    data=csv_data,
    file_name="netflix_filtered_data.csv",
    mime="text/csv"
)

# ---------------- FOOTER ----------------
st.markdown("---")

st.markdown(
    '<div class="footer">Netflix Data Analysis Dashboard | Developed using Python, Pandas, Streamlit and Plotly</div>',
    unsafe_allow_html=True
)
