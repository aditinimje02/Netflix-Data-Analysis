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
    df["title"] = df["title"].fillna("")
    return df


df = load_data()

# ---------------- PREMIUM NETFLIX CSS ----------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');

:root {
    --netflix-red: #E50914;
    --deep-red: #B20710;
    --bg: #080808;
    --panel: #171717;
    --panel-soft: #202020;
    --muted: #A7A7A7;
    --line: #303030;
}

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

.stApp {
    background:
        radial-gradient(ellipse at 50% -15%, rgba(229, 9, 20, 0.17), transparent 42%),
        #080808;
    color: #F5F5F5;
}

[data-testid="stHeader"] {
    background: rgba(8, 8, 8, 0.92);
}
[data-testid="stToolbar"] { right: 1rem; }
[data-testid="stDecoration"] { background: var(--netflix-red); height: 3px; }

.block-container {
    max-width: 1500px;
    padding-top: 2rem;
    padding-bottom: 2.5rem;
}

h1, h2, h3, h4, p, label, span {
    color: #F5F5F5;
}

.main-hero {
    position: relative;
    overflow: hidden;
    padding: 27px 30px 25px;
    margin-bottom: 22px;
    border: 1px solid rgba(229, 9, 20, 0.32);
    border-radius: 18px;
    background: linear-gradient(115deg, #1A0809 0%, #171717 48%, #101010 100%);
    box-shadow: 0 12px 35px rgba(0,0,0,.28);
}
.main-hero:after {
    content: "N";
    position: absolute;
    right: 28px;
    top: -43px;
    font-size: 190px;
    line-height: 1;
    font-weight: 800;
    color: rgba(229, 9, 20, 0.09);
    pointer-events: none;
}
.hero-kicker {
    color: #F05A60;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 3px;
    text-transform: uppercase;
    margin-bottom: 7px;
}
.hero-title {
    color: #FFFFFF;
    font-size: clamp(27px, 3vw, 39px);
    line-height: 1.15;
    font-weight: 800;
    letter-spacing: .5px;
    margin: 0;
}
.hero-title span { color: var(--netflix-red); }
.hero-subtitle {
    color: #BDBDBD;
    font-size: 14px;
    margin-top: 9px;
    max-width: 650px;
}
.section-heading {
    font-size: 18px;
    font-weight: 700;
    color: #FFFFFF;
    margin: 7px 0 12px;
}
.section-heading span { color: var(--netflix-red); }

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #171717 0%, #101010 100%);
    border-right: 1px solid #3A1719;
}
[data-testid="stSidebar"] > div:first-child { background: transparent; }
[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3,
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] span {
    color: #F4F4F4 !important;
}
.sidebar-brand {
    font-size: 22px;
    font-weight: 800;
    letter-spacing: .4px;
    color: #FFFFFF;
}
.sidebar-brand span { color: var(--netflix-red); }
.sidebar-note {
    color: #AFAFAF;
    font-size: 12px;
    line-height: 1.5;
}
[data-testid="stSidebar"] [data-baseweb="select"] > div {
    background: #252525 !important;
    border: 1px solid #5A2528 !important;
    border-radius: 9px !important;
}
[data-testid="stSidebar"] [data-baseweb="select"] * {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
}
[data-baseweb="popover"], [data-baseweb="menu"], [role="listbox"] {
    background: #252525 !important;
}
[role="option"] { color: #FFFFFF !important; background: #252525 !important; }
[role="option"]:hover { background: #8F080F !important; }

div[data-testid="stMetric"] {
    background: linear-gradient(145deg, #202020, #151515);
    border: 1px solid #3A3030;
    border-left: 3px solid var(--netflix-red);
    border-radius: 13px;
    padding: 17px 18px;
    min-height: 112px;
    box-shadow: 0 8px 20px rgba(0,0,0,.18);
}
[data-testid="stMetricLabel"] {
    color: #BDBDBD !important;
    font-size: 12px !important;
    font-weight: 600 !important;
}
[data-testid="stMetricValue"] {
    color: #FFFFFF !important;
    font-size: 29px !important;
    font-weight: 800 !important;
}
[data-testid="stMetricDelta"] { color: #BBBBBB !important; }

[data-testid="stPlotlyChart"] {
    background: linear-gradient(145deg, #1C1C1C, #141414);
    border: 1px solid #303030;
    border-radius: 13px;
    padding: 7px 7px 2px;
    box-shadow: 0 8px 22px rgba(0,0,0,.16);
}
[data-testid="stPlotlyChart"] > div { border-radius: 10px; }

.stTextInput input {
    background: #202020 !important;
    color: #FFFFFF !important;
    border: 1px solid #494949 !important;
    border-radius: 9px !important;
}
.stTextInput input:focus {
    border-color: var(--netflix-red) !important;
    box-shadow: 0 0 0 1px var(--netflix-red) !important;
}
.stDownloadButton button {
    background: linear-gradient(90deg, #B20710, #E50914) !important;
    color: #FFFFFF !important;
    border: 0 !important;
    border-radius: 9px !important;
    padding: 9px 18px !important;
    font-weight: 700 !important;
    transition: .2s ease;
}
.stDownloadButton button:hover {
    background: #F6121D !important;
    transform: translateY(-1px);
}
[data-testid="stExpander"] {
    background: #171717;
    border: 1px solid #343434;
    border-radius: 11px;
}
[data-testid="stDataFrame"] {
    border: 1px solid #353535;
    border-radius: 10px;
}
hr {
    border-color: #303030 !important;
    margin: 20px 0 !important;
}
div[data-testid="stAlert"] { border-radius: 9px; }
.footer {
    color: #858585;
    text-align: center;
    font-size: 12px;
    padding: 13px 5px 5px;
}
.small-caption {
    color: #999999;
    font-size: 12px;
}
@media (max-width: 800px) {
    .main-hero { padding: 22px 20px; }
    .main-hero:after { font-size: 120px; right: 5px; top: -15px; }
}
</style>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------
st.sidebar.markdown(
    '<div class="sidebar-brand">NETFLIX <span>INSIGHTS</span></div>'
    '<div class="sidebar-note">Explore the catalogue with interactive filters.</div>',
    unsafe_allow_html=True
)
st.sidebar.markdown("---")

st.sidebar.markdown("### 🎞️ Content Type")
content_types = ["All"] + sorted(df["type"].dropna().unique().tolist())
selected_type = st.sidebar.selectbox("Select content type", content_types)

st.sidebar.markdown("### 📅 Release Year")
years = sorted(df["release_year"].dropna().astype(int).unique(), reverse=True)
selected_year = st.sidebar.selectbox("Select release year", ["All"] + years)

st.sidebar.markdown("---")
st.sidebar.markdown("### About this dashboard")
st.sidebar.markdown(
    '<div class="sidebar-note">A visual overview of Netflix movies and TV shows, '
    'including genres, countries, ratings and release trends.</div>',
    unsafe_allow_html=True
)
st.sidebar.markdown("---")
st.sidebar.caption("Built with Python · Pandas · Streamlit · Plotly")

# ---------------- FILTER DATA ----------------
filtered_df = df.copy()

if selected_type != "All":
    filtered_df = filtered_df[filtered_df["type"] == selected_type]

if selected_year != "All":
    filtered_df = filtered_df[filtered_df["release_year"] == selected_year]

# ---------------- HERO ----------------
st.markdown("""
<div class="main-hero">
    <div class="hero-kicker">Streaming catalogue • Data insights</div>
    <div class="hero-title">NETFLIX <span>DATA ANALYSIS</span></div>
    <div class="hero-subtitle">
        Discover movies, TV shows, audience ratings and content trends through an
        interactive view of the Netflix catalogue.
    </div>
</div>
""", unsafe_allow_html=True)

# ---------------- KPI CARDS ----------------
total_titles = len(filtered_df)
total_movies = len(filtered_df[filtered_df["type"] == "Movie"])
total_shows = len(filtered_df[filtered_df["type"] == "TV Show"])
total_countries = (
    df[df["country"] != "Unknown"]["country"]
    .str.split(", ").explode().nunique()
)

st.markdown('<div class="section-heading">Overview <span>at a glance</span></div>', unsafe_allow_html=True)
k1, k2, k3, k4 = st.columns(4)
k1.metric("🎬 Total Titles", f"{total_titles:,}")
k2.metric("🍿 Movies", f"{total_movies:,}")
k3.metric("📺 TV Shows", f"{total_shows:,}")
k4.metric("🌍 Countries", f"{total_countries:,}")

st.markdown("---")

# ---------------- CHART DESIGN ----------------
def style_chart(fig, height=300):
    fig.update_layout(
        template="plotly_dark",
        title_text="",
        height=height,
        paper_bgcolor="#1C1C1C",
        plot_bgcolor="#1C1C1C",
        font=dict(family="DM Sans, Arial", color="#F5F5F5", size=12),
        margin=dict(l=25, r=20, t=25, b=35),
        legend=dict(font=dict(color="#EEEEEE", size=11)),
        hoverlabel=dict(bgcolor="#292929", font_color="#FFFFFF"),
        coloraxis_colorbar=dict(tickfont=dict(color="#EEEEEE"))
    )
    fig.update_xaxes(
        title_font=dict(color="#DDDDDD"),
        tickfont=dict(color="#DDDDDD"),
        gridcolor="#383838",
        zerolinecolor="#555555"
    )
    fig.update_yaxes(
        title_font=dict(color="#DDDDDD"),
        tickfont=dict(color="#DDDDDD"),
        gridcolor="#383838",
        zerolinecolor="#555555"
    )
    return fig


def show_empty_chart(message="No data available for the selected filters."):
    st.info(message)


# ---------------- CHARTS 1 & 2 ----------------
col1, col2 = st.columns(2, gap="large")

with col1:
    st.markdown("#### 🎥 Movies vs TV Shows")
    type_data = filtered_df["type"].value_counts().reset_index()
    type_data.columns = ["Type", "Count"]

    if not type_data.empty:
        fig1 = px.pie(
            type_data,
            names="Type",
            values="Count",
            hole=0.62,
            color="Type",
            color_discrete_map={"Movie": "#E50914", "TV Show": "#777777"}
        )
        fig1.update_traces(
            textinfo="percent+label",
            textfont=dict(color="white", size=12),
            marker=dict(line=dict(color="#1C1C1C", width=3)),
            hovertemplate="%{label}: %{value:,}<extra></extra>"
        )
        fig1.add_annotation(
            text=f"<b>{total_titles:,}</b><br><span style='font-size:10px'>TITLES</span>",
            x=0.5, y=0.5, showarrow=False,
            font=dict(size=18, color="white")
        )
        st.plotly_chart(style_chart(fig1, 310), use_container_width=True,
                        config={"displayModeBar": False})
    else:
        show_empty_chart()

with col2:
    st.markdown("#### 🌍 Top 10 Countries")
    country_data = (
        filtered_df[filtered_df["country"] != "Unknown"]["country"]
        .str.split(", ").explode().value_counts().head(10).reset_index()
    )
    country_data.columns = ["Country", "Count"]

    if not country_data.empty:
        fig2 = px.bar(
            country_data, x="Count", y="Country", orientation="h",
            color="Count", color_continuous_scale=["#650000", "#E50914"]
        )
        fig2.update_layout(coloraxis_showscale=False)
        fig2.update_yaxes(autorange="reversed")
        fig2.update_traces(
            marker_line_width=0,
            hovertemplate="%{y}: %{x:,} titles<extra></extra>"
        )
        st.plotly_chart(style_chart(fig2, 310), use_container_width=True,
                        config={"displayModeBar": False})
    else:
        show_empty_chart()

# ---------------- CHARTS 3 & 4 ----------------
col3, col4 = st.columns(2, gap="large")

with col3:
    st.markdown("#### 🎭 Top 10 Genres")
    genre_data = (
        filtered_df["listed_in"].str.split(", ").explode()
        .value_counts().head(10).reset_index()
    )
    genre_data.columns = ["Genre", "Count"]

    if not genre_data.empty:
        fig3 = px.bar(
            genre_data, x="Count", y="Genre", orientation="h",
            color="Count", color_continuous_scale=["#650000", "#E50914"]
        )
        fig3.update_layout(coloraxis_showscale=False)
        fig3.update_yaxes(autorange="reversed")
        fig3.update_traces(
            marker_line_width=0,
            hovertemplate="%{y}: %{x:,} titles<extra></extra>"
        )
        st.plotly_chart(style_chart(fig3, 310), use_container_width=True,
                        config={"displayModeBar": False})
    else:
        show_empty_chart()

with col4:
    st.markdown("#### 📈 Content Release Trend")
    trend_data = (
        filtered_df.dropna(subset=["release_year"])
        .groupby("release_year").size().reset_index(name="Total Content")
    )

    if not trend_data.empty:
        fig4 = px.area(
            trend_data, x="release_year", y="Total Content"
        )
        fig4.update_traces(
            line=dict(color="#E50914", width=3),
            fillcolor="rgba(229, 9, 20, 0.16)",
            hovertemplate="Year: %{x}<br>Titles: %{y:,}<extra></extra>"
        )
        fig4.update_layout(showlegend=False)
        st.plotly_chart(style_chart(fig4, 310), use_container_width=True,
                        config={"displayModeBar": False})
    else:
        show_empty_chart()

# ---------------- CHARTS 5 & 6 ----------------
col5, col6 = st.columns(2, gap="large")

with col5:
    st.markdown("#### ⭐ Content Rating Distribution")
    rating_data = filtered_df["rating"].value_counts().head(10).reset_index()
    rating_data.columns = ["Rating", "Count"]

    if not rating_data.empty:
        fig5 = px.bar(
            rating_data, x="Rating", y="Count",
            color="Count", color_continuous_scale=["#650000", "#E50914"]
        )
        fig5.update_layout(coloraxis_showscale=False)
        fig5.update_traces(
            marker_line_width=0,
            hovertemplate="%{x}: %{y:,} titles<extra></extra>"
        )
        st.plotly_chart(style_chart(fig5, 310), use_container_width=True,
                        config={"displayModeBar": False})
    else:
        show_empty_chart()

with col6:
    st.markdown("#### 📅 Movies vs TV Shows by Year")
    year_type_data = (
        filtered_df.dropna(subset=["release_year"])
        .groupby(["release_year", "type"]).size().reset_index(name="Count")
    )

    if not year_type_data.empty:
        fig6 = px.bar(
            year_type_data, x="release_year", y="Count",
            color="type", barmode="group",
            color_discrete_map={"Movie": "#E50914", "TV Show": "#888888"}
        )
        fig6.update_traces(
            hovertemplate="Year: %{x}<br>%{fullData.name}: %{y:,}<extra></extra>"
        )
        st.plotly_chart(style_chart(fig6, 310), use_container_width=True,
                        config={"displayModeBar": False})
    else:
        show_empty_chart()

# ---------------- ADDITIONAL FEATURES ----------------
st.markdown("---")
st.markdown('<div class="section-heading">✨ Explore the <span>catalogue</span></div>',
            unsafe_allow_html=True)

st.markdown("#### 🔎 Search Netflix Titles")
search_text = st.text_input(
    "Search by movie or TV show name",
    placeholder="Type a title, for example: Stranger Things"
)

if search_text:
    search_result = filtered_df[
        filtered_df["title"].str.contains(search_text, case=False, na=False)
    ]
    if not search_result.empty:
        st.success(f"{len(search_result):,} matching title(s) found")
        st.dataframe(
            search_result[["title", "type", "release_year", "rating", "country", "listed_in"]],
            use_container_width=True,
            hide_index=True
        )
    else:
        st.warning("No matching titles found. Try another title.")

# ---------------- DATASET PREVIEW ----------------
st.markdown("#### 📊 Dataset Preview")
with st.expander("Open filtered Netflix dataset"):
    st.caption(f"Showing {len(filtered_df):,} records based on the selected filters.")
    st.dataframe(filtered_df, use_container_width=True, hide_index=True)

# ---------------- DOWNLOAD ----------------
st.markdown("#### ⬇️ Download filtered data")
st.markdown(
    '<div class="small-caption">Export the data currently displayed after applying your filters.</div>',
    unsafe_allow_html=True
)
csv_data = filtered_df.to_csv(index=False).encode("utf-8")
st.download_button(
    label="Download Filtered Dataset",
    data=csv_data,
    file_name="netflix_filtered_data.csv",
    mime="text/csv"
)

# ---------------- FOOTER ----------------
st.markdown("---")
st.markdown(
    '<div class="footer">NETFLIX DATA ANALYSIS DASHBOARD · Built with Python, Pandas, Streamlit & Plotly</div>',
    unsafe_allow_html=True
)
