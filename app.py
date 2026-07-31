import pandas as pd
import plotly.express as px
import streamlit as st


st.set_page_config(
    page_title="Titanic EDA Dashboard",
    page_icon="🚢",
    layout="wide",
    initial_sidebar_state="expanded",
)


@st.cache_data
def load_data():
    return pd.read_csv("titanic_cleaned_kaggle.csv")


df = load_data()

st.markdown(
    """
    <style>
        header[data-testid="stHeader"],
        div[data-testid="stToolbar"],
        div[data-testid="stStatusWidget"],
        #MainMenu,
        footer {
            visibility: hidden;
            height: 0;
        }

        button[kind="header"] {
            display: none;
        }

        .page-header {
            display: flex;
            justify-content: space-between;
            align-items: flex-end;
            gap: 1rem;
            padding: 0.2rem 0 1.1rem;
            margin-bottom: 1rem;
            border-bottom: 1px solid rgba(255, 255, 255, 0.08);
        }

        .page-header h1 {
            color: white;
            margin: 0.12rem 0 0;
            font-size: 2.65rem;
            line-height: 1.02;
            letter-spacing: -0.04em;
        }

        .page-header p {
            color: var(--muted);
            margin: 0.65rem 0 0;
            max-width: 52rem;
            font-size: 0.96rem;
            line-height: 1.55;
        }

        .page-kicker {
            color: var(--accent);
            text-transform: uppercase;
            letter-spacing: 0.24em;
            font-size: 0.74rem;
            font-weight: 800;
        }

        .page-meta {
            display: flex;
            flex-wrap: wrap;
            justify-content: flex-end;
            gap: 0.55rem;
        }

        .meta-chip {
            display: inline-flex;
            align-items: center;
            padding: 0.42rem 0.72rem;
            border-radius: 999px;
            border: 1px solid rgba(255, 255, 255, 0.14);
            background: rgba(255, 255, 255, 0.05);
            color: white;
            font-size: 0.84rem;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="page-header">
        <div>
            <div class="page-kicker">Titanic EDA Dashboard</div>
            <h1>Passenger survival, reimagined</h1>
            <p>
                Explore how class, age, fare, gender, and embarkation shaped outcomes across the
                Titanic manifest with a cleaner, more polished dashboard experience.
            </p>
        </div>
        <div class="page-meta">
            <span class="meta-chip">Cleaned dataset</span>
            <span class="meta-chip">Interactive filters</span>
            <span class="meta-chip">Plotly visuals</span>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <style>
        :root {
            --bg: #0f172a;
            --panel: rgba(15, 23, 42, 0.72);
            --panel-strong: rgba(15, 23, 42, 0.9);
            --card: rgba(255, 255, 255, 0.06);
            --card-border: rgba(255, 255, 255, 0.12);
            --text: #e5eefc;
            --muted: #9fb2d4;
            --accent: #38bdf8;
            --accent-2: #f59e0b;
            --good: #86efac;
            --bad: #fca5a5;
        }

        .stApp {
            background:
                radial-gradient(circle at top left, rgba(56, 189, 248, 0.16), transparent 30%),
                radial-gradient(circle at top right, rgba(245, 158, 11, 0.14), transparent 28%),
                linear-gradient(180deg, #07111f 0%, #0b1324 45%, #111827 100%);
            color: var(--text);
        }

        .block-container {
            padding-top: 2rem;
            padding-bottom: 2rem;
        }

        .hero {
            background: linear-gradient(135deg, rgba(56, 189, 248, 0.10), rgba(245, 158, 11, 0.08));
            border: 1px solid rgba(255, 255, 255, 0.10);
            border-radius: 24px;
            padding: 1rem 1.2rem;
            margin-bottom: 0.9rem;
            box-shadow: 0 16px 42px rgba(0, 0, 0, 0.18);
            backdrop-filter: blur(10px);
        }

        .eyebrow {
            text-transform: uppercase;
            letter-spacing: 0.24em;
            font-size: 0.71rem;
            color: var(--accent);
            font-weight: 700;
            margin-bottom: 0.35rem;
        }

        .hero h1 {
            color: white;
            margin: 0;
            font-size: 1.65rem;
            line-height: 1.08;
        }

        .hero p {
            margin: 0.55rem 0 0;
            color: var(--muted);
            max-width: 58rem;
            font-size: 0.93rem;
        }

        .metric-card, .info-card {
            background: var(--card);
            border: 1px solid var(--card-border);
            border-radius: 22px;
            padding: 1rem 1.1rem;
            box-shadow: 0 16px 40px rgba(0, 0, 0, 0.16);
        }

        .metric-label {
            color: var(--muted);
            font-size: 0.85rem;
            margin-bottom: 0.35rem;
        }

        .metric-value {
            color: white;
            font-size: 2rem;
            font-weight: 800;
            line-height: 1;
        }

        .metric-delta {
            margin-top: 0.35rem;
            font-size: 0.84rem;
            color: var(--muted);
        }

        .section-title {
            color: white;
            font-size: 1.2rem;
            font-weight: 700;
            margin: 0.5rem 0 0.75rem;
        }

        .sidebar .sidebar-content {
            background: linear-gradient(180deg, rgba(15, 23, 42, 0.92), rgba(15, 23, 42, 0.78));
        }

        .stSidebar {
            background: rgba(5, 12, 24, 0.92);
            border-right: 1px solid rgba(255, 255, 255, 0.08);
        }

        .stSidebar h2, .stSidebar label, .stSidebar p, .stSidebar span {
            color: var(--text) !important;
        }

        .pill-row {
            display: flex;
            flex-wrap: wrap;
            gap: 0.55rem;
            margin-top: 0.9rem;
        }

        .pill {
            display: inline-flex;
            align-items: center;
            gap: 0.35rem;
            padding: 0.45rem 0.75rem;
            border-radius: 999px;
            border: 1px solid rgba(255, 255, 255, 0.14);
            background: rgba(255, 255, 255, 0.05);
            color: white;
            font-size: 0.86rem;
        }

        .info-card strong {
            color: white;
        }

        .info-card {
            color: var(--muted);
            line-height: 1.55;
        }

        div[data-testid="stMetric"] {
            background: linear-gradient(180deg, rgba(255, 255, 255, 0.08), rgba(255, 255, 255, 0.04));
            border: 1px solid rgba(255, 255, 255, 0.10);
            border-radius: 22px;
            padding: 0.9rem 1rem;
            box-shadow: 0 16px 40px rgba(0, 0, 0, 0.14);
            min-height: 102px;
        }

        div[data-testid="stMetric"] label {
            color: var(--muted) !important;
        }

        div[data-testid="stMetric"] [data-testid="stMetricValue"] {
            font-size: 1.7rem;
        }

        div[data-testid="stMetric"] [data-testid="stMetricDelta"] {
            color: var(--muted) !important;
        }

        .stDataFrame, .stPlotlyChart {
            border-radius: 18px;
            overflow: hidden;
        }

        [data-testid="stSidebar"] {
            background:
                radial-gradient(circle at top, rgba(56, 189, 248, 0.16), transparent 30%),
                linear-gradient(180deg, rgba(6, 12, 24, 0.98), rgba(10, 16, 31, 0.94));
            border-right: 1px solid rgba(255, 255, 255, 0.08);
        }

        [data-testid="stSidebar"] > div:first-child {
            padding-top: 1.1rem;
        }

        .sidebar-header {
            background: rgba(255, 255, 255, 0.05);
            border: 1px solid rgba(255, 255, 255, 0.10);
            border-radius: 22px;
            padding: 1rem 1rem 0.95rem;
            margin-bottom: 1rem;
        }

        .sidebar-header h2 {
            margin: 0;
            color: white;
            font-size: 1.1rem;
            letter-spacing: -0.02em;
        }

        .sidebar-header p {
            margin: 0.45rem 0 0;
            color: var(--muted);
            font-size: 0.86rem;
            line-height: 1.45;
        }

        [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p,
        [data-testid="stSidebar"] label {
            color: var(--text) !important;
        }

        [data-testid="stSidebar"] [data-baseweb="select"],
        [data-testid="stSidebar"] [data-baseweb="select"] > div,
        [data-testid="stSidebar"] [data-baseweb="input"] {
            background-color: rgba(255, 255, 255, 0.04) !important;
            border-color: rgba(255, 255, 255, 0.10) !important;
            color: white !important;
            border-radius: 14px !important;
        }

        [data-testid="stSidebar"] [data-baseweb="tag"] {
            background: rgba(56, 189, 248, 0.18);
            color: white;
        }

        .chart-card {
            background: rgba(255, 255, 255, 0.04);
            border: 1px solid rgba(255, 255, 255, 0.10);
            border-radius: 22px;
            padding: 0.9rem 1rem 0.55rem;
            margin-bottom: 0.95rem;
            box-shadow: 0 14px 36px rgba(0, 0, 0, 0.14);
        }

        .chart-title {
            color: white;
            font-size: 1.02rem;
            font-weight: 750;
            margin: 0;
        }

        .chart-subtitle {
            color: var(--muted);
            font-size: 0.86rem;
            margin: 0.28rem 0 0.6rem;
            line-height: 1.45;
        }
    </style>
    """,
    unsafe_allow_html=True,
)


st.markdown(
    """
    <div class="hero">
        <div class="eyebrow">Snapshot</div>
        <h1>Quick look at Titanic survival patterns</h1>
        <p>
            Use the filters below to narrow the dataset, then compare the KPI cards and charts
            for survival differences across class, age, fare, gender, and embarkation.
        </p>
        <div class="pill-row">
            <span class="pill">📊 Filters</span>
            <span class="pill">⚡ KPI cards</span>
            <span class="pill">📈 Charts</span>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)


st.sidebar.markdown(
    """
    <div class="sidebar-header">
        <h2>Filters</h2>
        <p>Refine the passenger set to compare survival patterns across class, age, fare, gender, and embarkation.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

class_options = sorted(df["Pclass"].dropna().unique().tolist())
sex_options = sorted(df["Sex"].dropna().unique().tolist())
embarked_options = sorted(df["Embarked"].dropna().unique().tolist())
survival_options = {
    "All": None,
    "Survived only": 1,
    "Did not survive": 0,
}

selected_classes = st.sidebar.multiselect(
    "Passenger class",
    class_options,
    default=class_options,
)

selected_sexes = st.sidebar.multiselect(
    "Gender",
    sex_options,
    default=sex_options,
)

selected_embarked = st.sidebar.multiselect(
    "Port of embarkation",
    embarked_options,
    default=embarked_options,
)

selected_survival_label = st.sidebar.selectbox(
    "Survival status",
    list(survival_options.keys()),
)

min_age = float(df["Age"].min())
max_age = float(df["Age"].max())
age_range = st.sidebar.slider(
    "Age range",
    min_value=min_age,
    max_value=max_age,
    value=(min_age, max_age),
)

min_fare = float(df["Fare"].min())
max_fare = float(df["Fare"].max())
fare_range = st.sidebar.slider(
    "Fare range",
    min_value=min_fare,
    max_value=max_fare,
    value=(min_fare, max_fare),
)

alone_only = st.sidebar.checkbox("Show only passengers traveling alone", value=False)

filtered_df = df.copy()
filtered_df = filtered_df[filtered_df["Pclass"].isin(selected_classes)]
filtered_df = filtered_df[filtered_df["Sex"].isin(selected_sexes)]
filtered_df = filtered_df[filtered_df["Embarked"].isin(selected_embarked)]
filtered_df = filtered_df[filtered_df["Age"].between(age_range[0], age_range[1])]
filtered_df = filtered_df[filtered_df["Fare"].between(fare_range[0], fare_range[1])]

if survival_options[selected_survival_label] is not None:
    filtered_df = filtered_df[filtered_df["Survived"] == survival_options[selected_survival_label]]

if alone_only:
    filtered_df = filtered_df[filtered_df["Is_Alone"] == 1]

st.markdown('<div class="section-title">Key Metrics</div>', unsafe_allow_html=True)

total_passengers = len(filtered_df)
survival_rate = filtered_df["Survived"].mean() * 100 if total_passengers else 0
avg_age = filtered_df["Age"].mean() if total_passengers else 0
avg_fare = filtered_df["Fare"].mean() if total_passengers else 0
female_share = (filtered_df["Sex"].eq("female").mean() * 100) if total_passengers else 0

metric_cols = st.columns(4)
metric_cols[0].metric("Passengers", f"{total_passengers:,}")
metric_cols[1].metric("Survival rate", f"{survival_rate:.1f}%")
metric_cols[2].metric("Average age", f"{avg_age:.1f}" if total_passengers else "0.0")
metric_cols[3].metric("Average fare", f"${avg_fare:.2f}" if total_passengers else "$0.00")

st.caption(f"Female share in the current selection: {female_share:.1f}%")

st.markdown("---")

if filtered_df.empty:
    st.warning("No passengers match the current filters. Try widening the age, fare, or class selections.")
    st.stop()

plot_template = "plotly_dark"
accent_colors = {0: "#f87171", 1: "#34d399"}


def chart_block(title: str, subtitle: str) -> None:
    st.markdown(
        f"""
        <div class="chart-card">
            <div class="chart-title">{title}</div>
            <div class="chart-subtitle">{subtitle}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

left, right = st.columns((1.15, 0.85), gap="large")

with left:
    chart_block(
        "Survival by Gender",
        "Grouped bars compare how many passengers survived versus did not survive within each gender.",
    )
    fig_gender = px.histogram(
        filtered_df,
        x="Sex",
        color="Survived",
        barmode="group",
        template=plot_template,
        color_discrete_map=accent_colors,
        category_orders={"Sex": ["female", "male"]},
        labels={"Sex": "Gender", "count": "Passengers", "Survived": "Survival"},
    )
    fig_gender.update_layout(
        legend_title_text="",
        margin=dict(l=10, r=10, t=20, b=10),
        height=380,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
    )
    fig_gender.update_traces(marker_line_width=0)
    fig_gender.update_xaxes(title_text="")
    fig_gender.update_yaxes(title_text="Passengers", gridcolor="rgba(255,255,255,0.08)")
    st.plotly_chart(fig_gender, use_container_width=True)

    chart_block(
        "Age Distribution",
        "Histogram plus box overlay shows how passenger ages are distributed by survival outcome.",
    )
    fig_age = px.histogram(
        filtered_df,
        x="Age",
        color="Survived",
        nbins=28,
        marginal="box",
        template=plot_template,
        color_discrete_map=accent_colors,
        labels={"Age": "Age", "Survived": "Survival"},
    )
    fig_age.update_layout(
        legend_title_text="",
        margin=dict(l=10, r=10, t=20, b=10),
        height=380,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
    )
    fig_age.update_traces(marker_line_width=0, opacity=0.9)
    fig_age.update_xaxes(title_text="Age", gridcolor="rgba(255,255,255,0.08)")
    fig_age.update_yaxes(title_text="Passengers", gridcolor="rgba(255,255,255,0.08)")
    st.plotly_chart(fig_age, use_container_width=True)

with right:
    chart_block(
        "Fare vs Survival",
        "Box plots compare the fare distribution for passengers who survived versus those who did not.",
    )
    fig_fare = px.box(
        filtered_df,
        x="Survived",
        y="Fare_Log",
        color="Survived",
        template=plot_template,
        color_discrete_map=accent_colors,
        labels={"Survived": "Survived", "Fare_Log": "Log fare"},
    )
    fig_fare.update_layout(
        showlegend=False,
        margin=dict(l=10, r=10, t=20, b=10),
        height=360,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
    )
    fig_fare.update_xaxes(title_text="Survival status", tickvals=[0, 1], ticktext=["Did not survive", "Survived"])
    fig_fare.update_yaxes(title_text="Log fare", gridcolor="rgba(255,255,255,0.08)")
    st.plotly_chart(fig_fare, use_container_width=True)

    chart_block(
        "Embarkation Patterns",
        "Grouped bars show survival counts across the three embarkation ports.",
    )
    emb_df = (
        filtered_df.groupby(["Embarked", "Survived"], as_index=False)
        .size()
        .rename(columns={"size": "Passengers"})
    )
    fig_embarked = px.bar(
        emb_df,
        x="Embarked",
        y="Passengers",
        color="Survived",
        barmode="group",
        template=plot_template,
        color_discrete_map=accent_colors,
        labels={"Embarked": "Embarked", "Passengers": "Passengers"},
    )
    fig_embarked.update_layout(
        legend_title_text="",
        margin=dict(l=10, r=10, t=20, b=10),
        height=360,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
    )
    fig_embarked.update_xaxes(title_text="Embarked port")
    fig_embarked.update_yaxes(title_text="Passengers", gridcolor="rgba(255,255,255,0.08)")
    st.plotly_chart(fig_embarked, use_container_width=True)

st.markdown("---")

insight_cols = st.columns(3)
insight_cols[0].markdown(
    """
    <div class="info-card">
        <strong>Class mattered.</strong><br>
        First-class passengers were much more likely to survive, suggesting access and priority played a major role.
    </div>
    """,
    unsafe_allow_html=True,
)
insight_cols[1].markdown(
    """
    <div class="info-card">
        <strong>Women and children first.</strong><br>
        Female passengers and younger children show a clear survival advantage in the filtered data.
    </div>
    """,
    unsafe_allow_html=True,
)
insight_cols[2].markdown(
    """
    <div class="info-card">
        <strong>Higher fares, higher odds.</strong><br>
        Ticket price acts as a useful proxy for socioeconomic status and correlates with stronger survival outcomes.
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown("### Passenger Snapshot")
st.dataframe(
    filtered_df.sort_values(["Survived", "Pclass", "Fare"], ascending=[False, True, False]).head(12),
    use_container_width=True,
    hide_index=True,
)
