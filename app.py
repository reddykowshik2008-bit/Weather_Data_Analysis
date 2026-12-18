import os
import pandas as pd
import streamlit as st
import plotly.express as px
import matplotlib.pyplot as plt
import seaborn as sns
from preprocessing import clean_weather_data
from database import save_to_database, read_query, DB_PATH

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Weatherly | India Weather Intelligence",
    page_icon="🌦️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- PROFESSIONAL RESPONSIVE THEME ----------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@500;600;700;800&display=swap');

:root {
    --bg: #071321;
    --panel: #102238;
    --panel-2: #142b42;
    --border: #29445d;
    --text: #edf5fc;
    --muted: #9fb3c7;
    --teal: #55d6c2;
    --blue: #63b8f2;
}
html, body, [class*="css"] { font-family: 'DM Sans', sans-serif; }
.stApp { background: radial-gradient(circle at 80% 0%, #102b3b 0%, var(--bg) 42%); color: var(--text); }
[data-testid="stHeader"] { background: rgba(7,19,33,.75); }
.block-container { max-width: 1500px; padding: 1.5rem 2rem 3rem; }
[data-testid="stSidebar"] {
    background: linear-gradient(180deg,#102238 0%,#091727 100%);
    border-right: 1px solid var(--border);
}
[data-testid="stSidebar"] * { color: var(--text); }
h1,h2,h3,h4 { font-family: 'Manrope', sans-serif !important; color: var(--text) !important; }
p, label, .stMarkdown { color: #c1d0de; }
.hero {
    background: linear-gradient(115deg,#123b55 0%,#14566a 48%,#167b70 100%);
    border: 1px solid rgba(129,226,211,.3); border-radius: 22px;
    padding: 28px 32px; margin: 0 0 22px;
    box-shadow: 0 16px 42px rgba(0,0,0,.22);
}
.hero-kicker { color:#a5eee0; font-size:11px; letter-spacing:2.2px; font-weight:800; text-transform:uppercase; }
.hero-title { color:#fff; font-family:'Manrope',sans-serif; font-size:clamp(25px,3vw,38px); font-weight:800; margin:7px 0; line-height:1.2; }
.hero-sub { color:#d4e9ee; font-size:14px; margin:0; }
.metric-card {
    background: linear-gradient(145deg,#162e45,#102238);
    border:1px solid var(--border); border-radius:17px;
    padding:18px 17px; min-height:124px; height:100%;
    box-shadow:0 8px 24px rgba(0,0,0,.16);
    overflow-wrap:anywhere;
}
.metric-label { color:#a8bdd0; font-size:10px; font-weight:800; letter-spacing:1px; text-transform:uppercase; }
.metric-value { color:#f5faff; font-family:'Manrope',sans-serif; font-size:clamp(21px,2vw,29px); font-weight:800; margin-top:10px; line-height:1.25; }
.metric-note { color:#72d9c7; font-size:11px; margin-top:7px; }
.section-head { font-family:'Manrope',sans-serif; font-size:21px; font-weight:800; color:#f2f7fc; margin:18px 0 3px; }
.section-sub { color:#91a9bd; font-size:12px; margin-bottom:13px; }
.insight {
    background:linear-gradient(110deg,#123d4b,#15354a);
    border:1px solid #286274; border-radius:14px; padding:16px; min-height:105px;
    margin:5px 0;
}
.insight strong { color:#9ce9da; font-size:16px; }
.small-muted { color:#91a9bd; font-size:11px; }
div[data-testid="stTabs"] button { color:#bdcddd; font-weight:700; }
div[data-testid="stTabs"] button[aria-selected="true"] { color:#7de1cf; border-bottom-color:#55cdb8; }
.stButton button, .stDownloadButton button {
    background:linear-gradient(90deg,#1b9b91,#39b7a5); color:#061b25;
    border:0; border-radius:10px; font-weight:800;
}
div[data-testid="stDataFrame"] { border:1px solid var(--border); border-radius:12px; }
hr { border-color:#263e55; }

/* Dark controls: multiselect, date input, select and text inputs */
[data-testid="stMultiSelect"] [data-baseweb="select"] > div,
[data-testid="stSelectbox"] [data-baseweb="select"] > div,
[data-testid="stDateInput"] input,
[data-testid="stTextInput"] input {
    background:#142b42 !important; color:#edf5fc !important;
    border:1px solid #36536c !important; border-radius:10px !important;
}
[data-testid="stMultiSelect"] [data-baseweb="tag"] {
    background:#176d70 !important; color:#ffffff !important; border-radius:7px;
}
[data-testid="stMultiSelect"] svg,
[data-testid="stSelectbox"] svg { fill:#dceaf5 !important; }
[data-baseweb="popover"], [data-baseweb="menu"] {
    background:#142b42 !important; border:1px solid #36536c !important;
}
[data-baseweb="menu"] * { color:#edf5fc !important; }
[data-testid="stDateInput"] button { color:#edf5fc !important; }
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p { color:#b8c9d9; }
[data-testid="stAlert"] { border-radius:12px; }
@media (max-width: 900px) {
    .block-container { padding:1rem 1rem 2rem; }
    .hero { padding:22px 20px; }
}
</style>
""", unsafe_allow_html=True)

# ---------------- DATA ----------------
@st.cache_data(show_spinner="Preparing weather data...")
def load_weather():
    cleaned_path = "data/cleaned_weather.csv"
    if os.path.exists(cleaned_path):
        data = pd.read_csv(cleaned_path, parse_dates=["date"])
    else:
        data, report = clean_weather_data()
    if not os.path.exists(DB_PATH):
        save_to_database(data)
    return data

try:
    df = load_weather()
except Exception as exc:
    st.error(f"Could not load the dataset: {exc}")
    st.info("Check that data/weather_daily.csv exists inside the project folder.")
    st.stop()

if not os.path.exists(DB_PATH):
    save_to_database(df)

# ---------------- SIDEBAR ----------------
with st.sidebar:
    st.markdown("## 🌦️ WEATHERLY")
    st.caption("INDIA WEATHER INTELLIGENCE")
    st.markdown("---")
    st.markdown("### Refine your analysis")
    city_list = sorted(df["city"].dropna().unique().tolist())
    selected_cities = st.multiselect("Select cities", city_list, default=city_list[:6])
    min_date = pd.to_datetime(df["date"]).min().date()
    max_date = pd.to_datetime(df["date"]).max().date()
    date_range = st.date_input(
        "Date range", value=(min_date, max_date),
        min_value=min_date, max_value=max_date
    )
    st.markdown("---")
    st.markdown("**Explore**")
    st.caption("Overview · Seasonal patterns · City comparison · Data & SQL")
    st.markdown("---")
    st.caption("Source: Open-Meteo / ERA5 via dataset publisher.")

if not selected_cities:
    st.warning("Please select at least one city in the sidebar.")
    st.stop()

filtered = df[df["city"].isin(selected_cities)].copy()
if isinstance(date_range, (tuple, list)) and len(date_range) == 2:
    start_date, end_date = date_range
    filtered = filtered[
        (pd.to_datetime(filtered["date"]).dt.date >= start_date) &
        (pd.to_datetime(filtered["date"]).dt.date <= end_date)
    ]
elif isinstance(date_range, (tuple, list)) and len(date_range) == 1:
    selected_date = date_range[0]
    filtered = filtered[pd.to_datetime(filtered["date"]).dt.date == selected_date]

if filtered.empty:
    st.warning("No records match the selected filters. Change the city or date range.")
    st.stop()

# ---------------- HEADER ----------------
st.markdown("""
<div class="hero">
  <div class="hero-kicker">DATA-DRIVEN CLIMATE EXPLORATION</div>
  <div class="hero-title">India Weather Intelligence</div>
  <p class="hero-sub">Explore temperature trends, rainfall behaviour and seasonal changes across Indian cities.</p>
</div>
""", unsafe_allow_html=True)

# ---------------- KPI CARDS ----------------
total_rows = len(filtered)
city_count = filtered["city"].nunique()
avg_temp = filtered["temperature_2m_mean"].mean()
avg_humidity = filtered["relative_humidity_2m_mean"].mean()
total_rain = filtered["precipitation_sum"].sum()

kpis = [
    ("WEATHER OBSERVATIONS", f"{total_rows:,}", "Records in current selection"),
    ("CITIES ANALYSED", f"{city_count}", "Indian cities selected"),
    ("MEAN TEMPERATURE", f"{avg_temp:.1f} °C", "Average daily temperature"),
    ("TOTAL RAINFALL", f"{total_rain:,.0f} mm", "Accumulated precipitation"),
]
kpi_cols = st.columns(4, gap="medium")
for col, (label, value, note) in zip(kpi_cols, kpis):
    with col:
        st.markdown(
            f'<div class="metric-card"><div class="metric-label">{label}</div>'
            f'<div class="metric-value">{value}</div>'
            f'<div class="metric-note">{note}</div></div>',
            unsafe_allow_html=True
        )

st.markdown(
    f'<p class="small-muted" style="text-align:right;margin-top:7px;">'
    f'Average relative humidity: <b>{avg_humidity:.1f}%</b></p>',
    unsafe_allow_html=True
)

# ---------------- CHART STYLE ----------------
chart_layout = dict(
    paper_bgcolor="#102238", plot_bgcolor="#102238",
    font=dict(color="#dce8f2", family="DM Sans"),
    margin=dict(l=22, r=22, t=48, b=30),
    xaxis=dict(gridcolor="#263e55", zerolinecolor="#263e55", automargin=True),
    yaxis=dict(gridcolor="#263e55", zerolinecolor="#263e55", automargin=True),
    legend=dict(bgcolor="rgba(0,0,0,0)")
)

st.markdown('<div class="section-head">Explore your weather data</div>', unsafe_allow_html=True)
st.markdown('<div class="section-sub">Interactive analytics based on your selected cities and date range.</div>', unsafe_allow_html=True)

tab_overview, tab_season, tab_cities, tab_data = st.tabs(
    ["✦ Overview", "☀ Seasonal patterns", "⌖ City comparison", "▤ Data & SQL"]
)

with tab_overview:
    monthly = filtered.copy()
    monthly["month_period"] = pd.to_datetime(monthly["date"]).dt.to_period("M").astype(str)
    temp_month = monthly.groupby("month_period", as_index=False)["temperature_2m_mean"].mean()
    rain_month = monthly.groupby("month_period", as_index=False)["precipitation_sum"].sum()

    left, right = st.columns(2, gap="large")
    with left:
        st.markdown("**Temperature through time**")
        fig = px.line(
            temp_month, x="month_period", y="temperature_2m_mean",
            markers=True,
            labels={"month_period": "Month", "temperature_2m_mean": "Mean temperature (°C)"}
        )
        fig.update_traces(line=dict(color="#55d6c2", width=3), marker=dict(size=6))
        fig.update_layout(**chart_layout, height=360, hovermode="x unified")
        st.plotly_chart(fig, use_container_width=True)
    with right:
        st.markdown("**Monthly rainfall**")
        fig = px.bar(
            rain_month, x="month_period", y="precipitation_sum",
            labels={"month_period": "Month", "precipitation_sum": "Rainfall (mm)"}
        )
        fig.update_traces(marker_color="#63b8f2", marker_line_width=0)
        fig.update_layout(**chart_layout, height=360)
        st.plotly_chart(fig, use_container_width=True)

    left, right = st.columns(2, gap="large")
    with left:
        st.markdown("**Humidity distribution**")
        fig = px.histogram(
            filtered, x="relative_humidity_2m_mean", nbins=24,
            labels={"relative_humidity_2m_mean": "Relative humidity (%)"}
        )
        fig.update_traces(marker_color="#a78bfa")
        fig.update_layout(**chart_layout, height=340)
        st.plotly_chart(fig, use_container_width=True)
    with right:
        st.markdown("**Weather variables relationship**")
        corr_cols = [
            "temperature_2m_mean", "precipitation_sum",
            "relative_humidity_2m_mean", "wind_speed_10m_max"
        ]
        corr = filtered[corr_cols].corr().round(2)
        fig = px.imshow(
            corr, text_auto=True, aspect="auto",
            color_continuous_scale="Tealgrn",
            labels=dict(color="Correlation")
        )
        fig.update_layout(**chart_layout, height=340)
        st.plotly_chart(fig, use_container_width=True)

    # ---------------- MATPLOTLIB & SEABORN CHARTS ----------------
    st.markdown("---")
    st.markdown("**Matplotlib and Seaborn visualizations**")
    st.caption("Four additional charts created with Matplotlib and Seaborn for the project requirements.")

    # Prepare monthly summaries and chart styling.
    chart_data = filtered.copy()
    chart_data["month_period"] = pd.to_datetime(chart_data["date"]).dt.to_period("M").astype(str)
    monthly_temperature = (
        chart_data.groupby("month_period", as_index=False)["temperature_2m_mean"]
        .mean()
    )
    monthly_rainfall = (
        chart_data.groupby("month_period", as_index=False)["precipitation_sum"]
        .sum()
    )

    sns.set_theme(style="darkgrid")
    chart_bg = "#102238"
    text_color = "#dce8f2"
    grid_color = "#29445d"

    chart_left, chart_right = st.columns(2, gap="large")

    with chart_left:
        st.markdown("**1. Monthly average temperature (Seaborn)**")
        fig, ax = plt.subplots(figsize=(8, 4))
        fig.patch.set_facecolor(chart_bg)
        ax.set_facecolor(chart_bg)
        sns.lineplot(
            data=monthly_temperature,
            x="month_period",
            y="temperature_2m_mean",
            marker="o",
            color="#55d6c2",
            linewidth=2.5,
            ax=ax
        )
        ax.set_xlabel("Month", color=text_color)
        ax.set_ylabel("Average temperature (°C)", color=text_color)
        ax.tick_params(axis="x", colors=text_color, rotation=45)
        ax.tick_params(axis="y", colors=text_color)
        ax.grid(color=grid_color, alpha=0.6)
        for spine in ax.spines.values():
            spine.set_color(grid_color)
        fig.tight_layout()
        st.pyplot(fig, use_container_width=True)
        plt.close(fig)

    with chart_right:
        st.markdown("**2. Monthly total rainfall (Seaborn)**")
        fig, ax = plt.subplots(figsize=(8, 4))
        fig.patch.set_facecolor(chart_bg)
        ax.set_facecolor(chart_bg)
        sns.barplot(
            data=monthly_rainfall,
            x="month_period",
            y="precipitation_sum",
            color="#63b8f2",
            ax=ax
        )
        ax.set_xlabel("Month", color=text_color)
        ax.set_ylabel("Total rainfall (mm)", color=text_color)
        ax.tick_params(axis="x", colors=text_color, rotation=45)
        ax.tick_params(axis="y", colors=text_color)
        ax.grid(axis="y", color=grid_color, alpha=0.6)
        ax.set_axisbelow(True)
        for spine in ax.spines.values():
            spine.set_color(grid_color)
        fig.tight_layout()
        st.pyplot(fig, use_container_width=True)
        plt.close(fig)

    chart_left, chart_right = st.columns(2, gap="large")

    with chart_left:
        st.markdown("**3. Relative humidity distribution (Matplotlib)**")
        fig, ax = plt.subplots(figsize=(8, 4))
        fig.patch.set_facecolor(chart_bg)
        ax.set_facecolor(chart_bg)
        ax.hist(
            filtered["relative_humidity_2m_mean"].dropna(),
            bins=24,
            color="#a78bfa",
            edgecolor="#102238",
            alpha=0.9
        )
        ax.set_xlabel("Relative humidity (%)", color=text_color)
        ax.set_ylabel("Number of observations", color=text_color)
        ax.tick_params(colors=text_color)
        ax.grid(axis="y", color=grid_color, alpha=0.6)
        ax.set_axisbelow(True)
        for spine in ax.spines.values():
            spine.set_color(grid_color)
        fig.tight_layout()
        st.pyplot(fig, use_container_width=True)
        plt.close(fig)

    with chart_right:
        st.markdown("**4. Weather variables correlation (Seaborn)**")
        correlation_columns = [
            "temperature_2m_mean",
            "precipitation_sum",
            "relative_humidity_2m_mean",
            "wind_speed_10m_max"
        ]
        correlation_matrix = filtered[correlation_columns].corr()
        fig, ax = plt.subplots(figsize=(8, 4))
        fig.patch.set_facecolor(chart_bg)
        ax.set_facecolor(chart_bg)
        sns.heatmap(
            correlation_matrix,
            annot=True,
            cmap="YlGnBu",
            fmt=".2f",
            linewidths=0.5,
            linecolor=grid_color,
            cbar=True,
            annot_kws={"color": "#071321"},
            ax=ax
        )
        ax.tick_params(colors=text_color)
        ax.set_xticklabels(ax.get_xticklabels(), rotation=25, ha="right", color=text_color)
        ax.set_yticklabels(ax.get_yticklabels(), rotation=0, color=text_color)
        fig.tight_layout()
        st.pyplot(fig, use_container_width=True)
        plt.close(fig)

with tab_season:
    season_order = ["Winter", "Summer", "Monsoon", "Post-Monsoon"]
    seasonal = filtered.groupby("season", as_index=False).agg(
        avg_temperature=("temperature_2m_mean", "mean"),
        total_rainfall=("precipitation_sum", "sum"),
        avg_humidity=("relative_humidity_2m_mean", "mean")
    )
    seasonal["season"] = pd.Categorical(
        seasonal["season"], categories=season_order, ordered=True
    )
    seasonal = seasonal.sort_values("season")
    left, right = st.columns(2, gap="large")
    with left:
        st.markdown("**Average temperature by season**")
        fig = px.bar(
            seasonal, x="season", y="avg_temperature", color="season",
            color_discrete_sequence=["#69b7e8", "#f5b85c", "#42c7b4", "#a78bfa"],
            labels={"season": "Season", "avg_temperature": "Temperature (°C)"}
        )
        fig.update_layout(**chart_layout, showlegend=False, height=360)
        st.plotly_chart(fig, use_container_width=True)
    with right:
        st.markdown("**Total rainfall by season**")
        fig = px.bar(
            seasonal, x="season", y="total_rainfall", color="season",
            color_discrete_sequence=["#69b7e8", "#f5b85c", "#42c7b4", "#a78bfa"],
            labels={"season": "Season", "total_rainfall": "Rainfall (mm)"}
        )
        fig.update_layout(**chart_layout, showlegend=False, height=360)
        st.plotly_chart(fig, use_container_width=True)

    st.markdown("**Temperature spread across seasons**")
    fig = px.box(
        filtered, x="season", y="temperature_2m_mean", color="season",
        color_discrete_sequence=["#69b7e8", "#f5b85c", "#42c7b4", "#a78bfa"],
        category_orders={"season": season_order},
        labels={"season": "Season", "temperature_2m_mean": "Mean temperature (°C)"}
    )
    fig.update_layout(**chart_layout, showlegend=False, height=390)
    st.plotly_chart(fig, use_container_width=True)
    st.dataframe(seasonal, use_container_width=True, hide_index=True)

with tab_cities:
    city_stats = filtered.groupby("city", as_index=False).agg(
        avg_temp=("temperature_2m_mean", "mean"),
        avg_humidity=("relative_humidity_2m_mean", "mean"),
        total_rain=("precipitation_sum", "sum")
    ).sort_values("avg_temp", ascending=False)

    left, right = st.columns(2, gap="large")
    with left:
        st.markdown("**Average temperature by city**")
        fig = px.bar(
            city_stats.sort_values("avg_temp"), x="avg_temp", y="city",
            orientation="h", color="avg_temp",
            color_continuous_scale=["#256d85", "#55d6be"],
            labels={"avg_temp": "Average temperature (°C)", "city": "City"}
        )
        fig.update_layout(**chart_layout, height=450, coloraxis_showscale=False)
        st.plotly_chart(fig, use_container_width=True)
    with right:
        st.markdown("**City rainfall comparison**")
        fig = px.bar(
            city_stats.sort_values("total_rain"), x="total_rain", y="city",
            orientation="h", color="total_rain",
            color_continuous_scale=["#244e73", "#56a8e8"],
            labels={"total_rain": "Total rainfall (mm)", "city": "City"}
        )
        fig.update_layout(**chart_layout, height=450, coloraxis_showscale=False)
        st.plotly_chart(fig, use_container_width=True)

    st.markdown("**City performance summary**")
    st.dataframe(city_stats.round(2), use_container_width=True, hide_index=True)

with tab_data:
    st.markdown("**Database insights powered by SQLite**")
    q1, q2 = st.columns(2, gap="large")
    with q1:
        st.markdown("**Average temperature by city**")
        result = read_query("""
            SELECT city, ROUND(AVG(temperature_2m_mean), 2) AS avg_temperature
            FROM weather_records GROUP BY city
            ORDER BY avg_temperature DESC LIMIT 10
        """)
        st.dataframe(result, use_container_width=True, hide_index=True)
    with q2:
        st.markdown("**Average humidity by season**")
        result = read_query("""
            SELECT season, ROUND(AVG(relative_humidity_2m_mean), 2) AS avg_humidity
            FROM weather_records GROUP BY season
            ORDER BY avg_humidity DESC
        """)
        st.dataframe(result, use_container_width=True, hide_index=True)

    st.markdown("**Highest rainfall observations**")
    wet = read_query("""
        SELECT date, city, precipitation_sum AS rainfall_mm
        FROM weather_records ORDER BY precipitation_sum DESC LIMIT 10
    """)
    st.dataframe(wet, use_container_width=True, hide_index=True)

    st.markdown("**Browse filtered records**")
    st.dataframe(filtered.head(1000), use_container_width=True, hide_index=True)
    st.caption("Showing up to 1,000 rows for a responsive dashboard.")

# ---------------- INSIGHTS FOOTER ----------------
city_summary = filtered.groupby("city")["temperature_2m_mean"].mean().sort_values(ascending=False)
wet_city = filtered.groupby("city")["precipitation_sum"].sum().sort_values(ascending=False)

st.markdown("---")
st.markdown('<div class="section-head">Highlights from this selection</div>', unsafe_allow_html=True)
a, b, c = st.columns(3, gap="medium")
a.markdown(
    f'<div class="insight">🌡️ Warmest selected city<br><strong>{city_summary.index[0]}</strong>'
    f'<br><span class="small-muted">{city_summary.iloc[0]:.1f} °C average temperature</span></div>',
    unsafe_allow_html=True
)
b.markdown(
    f'<div class="insight">🌧️ Highest rainfall total<br><strong>{wet_city.index[0]}</strong>'
    f'<br><span class="small-muted">{wet_city.iloc[0]:,.1f} mm accumulated rainfall</span></div>',
    unsafe_allow_html=True
)
c.markdown(
    f'<div class="insight">💧 Average humidity<br><strong>{avg_humidity:.1f}%</strong>'
    f'<br><span class="small-muted">Across selected records</span></div>',
    unsafe_allow_html=True
)

st.markdown("---")
st.markdown(
    '<p class="small-muted" style="text-align:center;">WEATHERLY · India Weather Intelligence · '
    'Academic data analytics project · Weather data: Open-Meteo / ERA5 via dataset publisher.</p>',
    unsafe_allow_html=True
)
