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
            background: linear-gradient(135deg, rgba(56, 189, 248, 0.14), rgba(245, 158, 11, 0.12));
            border: 1px solid rgba(255, 255, 255, 0.12);
            border-radius: 28px;
            padding: 1.5rem 1.75rem;
            box-shadow: 0 20px 60px rgba(0, 0, 0, 0.22);
            backdrop-filter: blur(10px);
        }

        .eyebrow {
            text-transform: uppercase;
            letter-spacing: 0.24em;
            font-size: 0.75rem;
            color: var(--accent);
            font-weight: 700;
            margin-bottom: 0.35rem;
        }

        .hero h1 {
            color: white;
            margin: 0;
            font-size: 2.25rem;
            line-height: 1.1;
        }

        .hero p {
            margin: 0.75rem 0 0;
            color: var(--muted);
            max-width: 62rem;
            font-size: 1rem;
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
            background: rgba(255, 255, 255, 0.05);
            border: 1px solid rgba(255, 255, 255, 0.1);
            border-radius: 18px;
            padding: 0.9rem 1rem;
            box-shadow: 0 16px 40px rgba(0, 0, 0, 0.12);
        }

        div[data-testid="stMetric"] label {
            color: var(--muted) !important;
        }

        .stDataFrame, .stPlotlyChart {
            border-radius: 18px;
            overflow: hidden;
        }
    </style>
    """,
    unsafe_allow_html=True,
)


st.markdown(
    """
    <div class="hero">
        <div class="eyebrow">Titanic Exploratory Dashboard</div>
        <h1>Elegant survival insights from the Titanic passenger manifest</h1>
        <p>
            Explore how class, gender, age, fare, and embarkation influenced survival outcomes.
            The layout is built for quick scanning, crisp visuals, and a more premium presentation.
        </p>
        <div class="pill-row">
            <span class="pill">📊 Interactive filters</span>
            <span class="pill">✨ Polished visuals</span>
            <span class="pill">🧭 Faster insight discovery</span>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)


st.sidebar.title("Filters")
st.sidebar.caption("Refine the passenger set to explore different survival patterns.")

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

st.markdown('<div class="section-title">Overview</div>', unsafe_allow_html=True)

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

left, right = st.columns((1.15, 0.85), gap="large")

with left:
    st.markdown('<div class="section-title">Survival by Gender</div>', unsafe_allow_html=True)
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
    st.plotly_chart(fig_gender, use_container_width=True)

    st.markdown('<div class="section-title">Age Distribution</div>', unsafe_allow_html=True)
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
    st.plotly_chart(fig_age, use_container_width=True)

with right:
    st.markdown('<div class="section-title">Fare vs Survival</div>', unsafe_allow_html=True)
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
    st.plotly_chart(fig_fare, use_container_width=True)

    st.markdown('<div class="section-title">Embarkation Patterns</div>', unsafe_allow_html=True)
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
