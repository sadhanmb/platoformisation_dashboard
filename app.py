
import pandas as pd

import streamlit as st
import plotly.graph_objects as go
import pandas as pdd
# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Engineering Excellence Metrics",
    page_icon="📊",
    layout="wide"
)


# ==========================================
# CUSTOM CSS
# ==========================================

st.markdown("""
<style>

.stApp {
    background-color: #f3f4f6;
}

.block-container {
    padding-top: 1rem;
    padding-bottom: 1rem;
    padding-left: 2rem;
    padding-right: 2rem;
    max-width: 1600px;
}

.main-title {
    text-align: left;
    font-size: 27px;
    font-weight: 800;
    color: #172033;
    border-top: 6px solid #b51e23;
    border-bottom: 2px solid #b51e23;
    padding: 15px 10px;
    margin-bottom: 18px;
}

.section-title {
    font-size: 21px;
    font-weight: 800;
    color: #172033;
    margin-bottom: 12px;
}

.dashboard-card {
    background-color: white;
    border: 1px solid #aeb5bd;
    border-radius: 14px;
    padding: 16px;
    margin-bottom: 14px;
}

table {
    width: 100%;
    border-collapse: collapse;
    text-align: center;
    font-size: 13px;
}

th {
    background-color: #172033;
    color: white;
    padding: 13px 5px;
    font-size: 14px;
}

td {
    background-color: #e6e8e9;
    padding: 12px 4px;
    border-bottom: 3px solid white;
}

.metric-name {
    text-align: left;
    font-weight: bold;
    color: #111827;
    min-width: 150px;
}

.target {
    background-color: #172033;
    color: white;
    font-weight: bold;
    font-size: 17px;
}

.good {
    color: #176b36;
    font-size: 20px;
    font-weight: bold;
}

.bad {
    color: #bd2824;
    font-size: 20px;
    font-weight: bold;
}

.count {
    font-size: 10px;
    color: #222222;
}

.description {
    font-size: 13px;
    color: #222222;
    margin-bottom: 10px;
    line-height: 1.5;
}

.action-item {
    font-size: 14px;
    color: #222222;
    margin-bottom: 12px;
    line-height: 1.5;
}

.subtitle {
    color: #777777;
    font-size: 13px;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# DASHBOARD TITLE
# ==========================================

st.markdown("""
<div class="main-title">
    ENGINEERING EXCELLENCE METRICS | INDIA | NOVEMBER 2026
</div>
""", unsafe_allow_html=True)

# Target and status legend

st.markdown("""
<div style="text-align:right; margin-bottom:15px; font-size:13px;">
    <span style="background:#172033; color:white;
    padding:8px 15px; border-radius:7px; font-weight:bold;">
        TARGET 100%
    </span>
    &nbsp;&nbsp;
    <span style="color:#176b36;">🟢 On track</span>
    &nbsp;&nbsp;
    <span style="color:#bd2824;">🔴 Challenge</span>
</div>
""", unsafe_allow_html=True)


# ==========================================
# METRICS DATA
# ==========================================

metrics = [
    {
        "name": "CI & CD Adoption (%)",
        "values": [53, 54, 20, 72],
        "counts": ["132/275-24", "97/229-50",
                   "50/267-15", "13/18"]
    },
    {
        "name": "JFrog Adoption (%)",
        "values": [70, 63, 26, 89],
        "counts": ["187/275-8", "113/229-50",
                   "65/267-15", "16/18"]
    },
    {
        "name": "Sonar Adoption (%)",
        "values": [68, 59, 19, 72],
        "counts": ["178/275-15", "105/229-51",
                   "48/267-15", "13/18"]
    },
    {
        "name": "Apps on GitHub (%)",
        "values": [71, 69, 33, 83],
        "counts": ["185/275-13", "124/229-50",
                   "82/267-15", "15/18"]
    },
    {
        "name": "SG IAM Adoption (%)",
        "values": [82, 58, 6, 39],
        "counts": ["210/275-18", "104/229-50",
                   "16/267-15", "7/18"]
    }
]


# ==========================================
# CREATE METRICS TABLE
# ==========================================

# ==========================================
# CREATE METRICS TABLE USING PANDAS
# ==========================================

table_data = []

for metric in metrics:

    row = {
        "Metrics": metric["name"],
        "Target": "100%"
    }

    for unit, value, count in zip(
        ["GBIS", "CFT", "GTE", "RBS"],
        metric["values"],
        metric["counts"]
    ):
        row[unit] = f"{value}% ({count})"

    table_data.append(row)

df = pd.DataFrame(table_data)


# Style the table


# ==========================================
# STYLE THE METRICS TABLE
# ==========================================

def color_percentage(value):
    percentage = int(value.split("%")[0])

    if percentage >= 70:
        return "color: #176b36; font-weight: bold;"

    return "color: #bd2824; font-weight: bold;"


styled_table = (
    df.style

    # Default cell styling
    .set_properties(
        **{
            "background-color": "#e6e8e9",
            "color": "#222222",
            "text-align": "center",
            "padding": "12px",
            "border": "1px solid #ffffff"
        }
    )

    # Green and red percentages
    .map(
        color_percentage,
        subset=["GBIS", "CFT", "GTE", "RBS"]
    )

    # Metric names
    .set_properties(
        subset=["Metrics"],
        **{
            "background-color": "#d4d7da",
            "color": "#172033",
            "font-weight": "bold",
            "text-align": "left"
        }
    )

    # Target column
    .set_properties(
        subset=["Target"],
        **{
            "background-color": "#172033",
            "color": "#ffffff",
            "font-weight": "bold"
        }
    )

    # Column headers
    .set_table_styles([
        {
            "selector": "th",
            "props": [
                ("background-color", "#172033"),
                ("color", "#ffffff"),
                ("font-weight", "bold"),
                ("text-align", "center"),
                ("padding", "12px")
            ]
        }
    ])
)



# ==========================================
# DASHBOARD LAYOUT
# ==========================================

left_col, right_col = st.columns(
    [2.1, 1],
    gap="medium"
)


# ==========================================
# LEFT COLUMN
# ==========================================


# ==========================================
# LEFT COLUMN
# ==========================================

with left_col:

    # Metrics table card

    with st.container(border=True):

        st.markdown(
            '<div class="section-title">'
            'Engineering Excellence Metrics'
            '</div>',
            unsafe_allow_html=True
        )

        st.dataframe(
            styled_table,
            use_container_width=True,
            hide_index=True,
            height=270
        )

    # Description of metrics

    st.markdown("""
    <div class="dashboard-card">

    <div class="section-title">
        Description of Metrics
    </div>

    <div class="description">
    ❖ <b>CI & CD Adoption (Jenkins/GitHub Actions):</b>
    Application has CI/CD implemented using Jenkins
    or GitHub Actions.
    </div>

    <div class="description">
    ❖ <b>JFrog Adoption:</b>
    Application uses JFrog Artifactory for
    artifact management.
    </div>

    <div class="description">
    ❖ <b>SG IAM Adoption:</b>
    Application is integrated with SG IAM for
    authentication and authorization.
    </div>

    <div class="description">
    ❖ <b>Apps on GitHub:</b>
    Production source code repository is hosted
    on GitHub.
    </div>

    <div class="description">
    ❖ <b>Sonar Adoption:</b>
    Code repository is integrated with SonarQube
    for code quality and security analysis.
    </div>

    </div>
    """, unsafe_allow_html=True)




st.markdown("""
    <div class="dashboard-card">

    <div class="section-title">
        Description of Metrics
    </div>

    <div class="description">
    ❖ <b>CI & CD Adoption (Jenkins/GitHub Actions):</b>
    Application has CI/CD implemented using Jenkins
    or GitHub Actions.
    </div>

    <div class="description">
    ❖ <b>JFrog Adoption:</b>
    Application uses JFrog Artifactory for
    artifact management.
    </div>

    <div class="description">
    ❖ <b>SG IAM Adoption:</b>
    Application is integrated with SG IAM for
    authentication and authorization.
    </div>

    <div class="description">
    ❖ <b>Apps on GitHub:</b>
    Production source code repository is hosted
    on GitHub.
    </div>

    <div class="description">
    ❖ <b>Sonar Adoption:</b>
    Code repository is integrated with SonarQube
    for code quality and security analysis.
    </div>

    </div>
    """, unsafe_allow_html=True)


# ==========================================
# RIGHT COLUMN
# ==========================================

with right_col:

    # Achievements heading

    st.markdown("""
    <div class="dashboard-card">

    <div class="section-title">
        Achievements
    </div>

    <div class="subtitle">
        Improvement since August 2026
    </div>

    <br>

    <div style="font-size:12px;">
        Percentage-point uplift by business unit
    </div>

    </div>
    """, unsafe_allow_html=True)


    # ======================================
    # ACHIEVEMENTS BAR CHART
    # ======================================

    chart_data = {
        "Metric": ["JFrog", "GitHub", "Sonar", "SG IAM"],

        "GBIS": [53, 56, 49, 9],

        "CFT": [16, 18, 12, 0],

        "RBS": [22, 16, 13, 0]
    }

    fig = go.Figure()

    colors = {
        "GBIS": "#12618b",
        "CFT": "#292b83",
        "RBS": "#bd5716"
    }

    for unit in ["GBIS", "CFT", "RBS"]:

        fig.add_trace(
            go.Bar(
                name=unit,
                x=chart_data["Metric"],
                y=chart_data[unit],
                marker_color=colors[unit],

                text=[
                    f"+{v}" if v > 0 else "0"
                    for v in chart_data[unit]
                ],

                textposition="outside"
            )
        )

    fig.update_layout(

        barmode="group",

        height=400,

        margin=dict(
            l=35,
            r=15,
            t=35,
            b=35
        ),

        yaxis=dict(
            title="Percentage points",
            range=[0, 70],
            dtick=20,
            gridcolor="#eeeeee"
        ),

        xaxis=dict(
            title="",
            tickfont=dict(
                size=11,
                color="#172033"
            )
        ),

        legend=dict(
            orientation="h",
            y=1.15,
            x=0,
            font=dict(size=10)
        ),

        plot_bgcolor="white",
        paper_bgcolor="white",

        font=dict(
            family="Arial",
            color="#172033"
        )
    )

    st.plotly_chart(
        fig,
        use_container_width=True,
        config={"displayModeBar": False}
    )


    # ======================================
    # ACTIONS TO IMPROVE METRICS
    # ======================================

    st.markdown("""
    <div class="dashboard-card">

    <div class="section-title">
        Actions to Improve Metrics
    </div>

    <div class="action-item">
    ❖ Keep data up to date in Platformization
    (Golden source).
    </div>

    <div class="action-item">
    ❖ Complete Sonar scans for all repositories
    within this year.
    </div>

    <div class="action-item">
    ❖ Configure Sonar for all production
    repositories.
    </div>

    <div class="action-item">
    ❖ Address JFrog vulnerabilities.
    </div>

    <div class="action-item">
    ❖ Update JFrog status in Platformization
    (Golden source).
    </div>

    <div class="action-item">
    ❖ Raise exceptions for applications where
    the metric is not applicable, excluding
    SaaS applications.
    </div>

    </div>
    """, unsafe_allow_html=True)


# ==========================================
# END OF DASHBOARD
# ==========================================
