
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Student Academic Performance Analysis",
    page_icon="🎓",
    layout="wide"
)

# ==========================================
# BLUE MONOCHROME THEME
# ==========================================

st.markdown("""
<style>

/* Main background */
.stApp,
[data-testid="stAppViewContainer"],
[data-testid="stMain"] {
    background-color: #EDF3FA !important;
    color: #172B4D !important;
}

/* Header */
[data-testid="stHeader"] {
    background-color: #EDF3FA !important;
}

/* General text */
html, body, p, span, label,
.stMarkdown, .stText {
    color: #294C7A;
}

/* Main title */
.main-title {
    font-size: 32px;
    font-weight: 800;
    color: #172B4D !important;
    margin-bottom: 5px;
}

/* Subtitle */
.subtitle {
    color: #6489C4 !important;
    font-size: 15px;
    margin-bottom: 25px;
}

/* Section title */
.section-title {
    color: #172B4D !important;
    font-size: 19px;
    font-weight: 700;
    margin-bottom: 12px;
}

/* Filter labels */
[data-testid="stWidgetLabel"] p,
[data-testid="stWidgetLabel"] label {
    color: #294C7A !important;
    font-weight: 700 !important;
}

/* Dropdown */
div[data-baseweb="select"] > div {
    background-color: #FFFFFF !important;
    border: 1px solid #8EABD4 !important;
    border-radius: 10px !important;
}

/* Dropdown text */
div[data-baseweb="select"] * {
    color: #172B4D !important;
}

/* Dropdown menu */
ul[role="listbox"],
li[role="option"] {
    background-color: #FFFFFF !important;
    color: #172B4D !important;
}

/* KPI cards */
.kpi-card {
    padding: 23px;
    border-radius: 15px;
    min-height: 125px;
    box-shadow: 0 4px 12px rgba(23, 43, 77, 0.10);
    border: 1px solid rgba(255,255,255,0.5);
}

.kpi-card-1 {
    background: #172B4D;
}

.kpi-card-2 {
    background: #294C7A;
}

.kpi-card-3 {
    background: #6489C4;
}

.kpi-card-4 {
    background: #C1D3EA;
}

/* KPI text */
.kpi-title {
    font-size: 13px;
    font-weight: 700;
    letter-spacing: 0.5px;
}

.kpi-value {
    font-size: 30px;
    font-weight: 800;
    margin-top: 9px;
}

/* KPI individual text colours */
.kpi-card-1 .kpi-title,
.kpi-card-1 .kpi-value,
.kpi-card-2 .kpi-title,
.kpi-card-2 .kpi-value {
    color: #FFFFFF !important;
}

.kpi-card-3 .kpi-title,
.kpi-card-3 .kpi-value {
    color: #FFFFFF !important;
}

.kpi-card-4 .kpi-title,
.kpi-card-4 .kpi-value {
    color: #172B4D !important;
}

/* Chart container */
div[data-testid="stPlotlyChart"] {
    background: #FFFFFF;
    border: 1px solid #DCE7F5;
    border-radius: 14px;
    padding: 10px;
    box-shadow: 0 3px 10px rgba(23, 43, 77, 0.05);
}

/* Alerts */
[data-testid="stAlert"] * {
    color: #172B4D !important;
}

/* Footer */
.footer-text {
    color: #6489C4 !important;
    font-size: 13px;
    text-align: center;
}

/* Responsive adjustments */
@media (max-width: 768px) {
    .main-title {
        font-size: 24px;
    }

    .kpi-value {
        font-size: 24px;
    }
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# LOAD DATASET
# ==========================================

@st.cache_data
def load_data():

    file_path = Path(__file__).parent / "StudentsPerformance.csv"

    data = pd.read_csv(file_path)

    # Remove lunch column
    data = data.drop(columns=["lunch"], errors="ignore")

    # Clean column names
    data.columns = data.columns.str.strip()

    return data


try:
    df = load_data()

except FileNotFoundError:

    st.error(
        "StudentsPerformance.csv was not found. "
        "Please place the CSV file in the same folder as app.py."
    )

    st.stop()


# ==========================================
# HEADER
# ==========================================

st.markdown(
    '<div class="main-title">'
    'Student Academic Performance Analysis'
    '</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'An interactive analysis of student examination performance '
    'across Mathematics, Reading and Writing.'
    '</div>',
    unsafe_allow_html=True
)


# ==========================================
# DASHBOARD FILTERS
# ==========================================

st.markdown(
    '<div class="section-title">Dashboard Filters</div>',
    unsafe_allow_html=True
)

filter1, filter2, filter3, filter4 = st.columns(4)


def create_filter(column, label):

    options = ["All"] + sorted(
        df[column].dropna().unique().tolist()
    )

    return st.selectbox(
        label,
        options,
        index=0
    )


with filter1:
    selected_gender = create_filter(
        "gender", "Gender"
    )

with filter2:
    selected_race = create_filter(
        "race/ethnicity", "Race / Ethnicity"
    )

with filter3:
    selected_parent = create_filter(
        "parental level of education",
        "Parental Education"
    )

with filter4:
    selected_preparation = create_filter(
        "test preparation course",
        "Test Preparation"
    )


st.markdown("")


# ==========================================
# APPLY FILTERS
# ==========================================

filtered_df = df.copy()

if selected_gender != "All":

    filtered_df = filtered_df[
        filtered_df["gender"] == selected_gender
    ]


if selected_race != "All":

    filtered_df = filtered_df[
        filtered_df["race/ethnicity"] == selected_race
    ]


if selected_parent != "All":

    filtered_df = filtered_df[
        filtered_df["parental level of education"]
        == selected_parent
    ]


if selected_preparation != "All":

    filtered_df = filtered_df[
        filtered_df["test preparation course"]
        == selected_preparation
    ]


# ==========================================
# KPI CARDS
# ==========================================

total_students = len(filtered_df)

if total_students > 0:

    average_math = filtered_df["math score"].mean()

    average_reading = filtered_df["reading score"].mean()

    average_writing = filtered_df["writing score"].mean()

else:

    average_math = 0
    average_reading = 0
    average_writing = 0


kpi1, kpi2, kpi3, kpi4 = st.columns(4)

kpi_data = [
    (kpi1, "TOTAL STUDENTS", f"{total_students:,}", "kpi-card-1"),
    (kpi2, "AVERAGE MATH SCORE", f"{average_math:.2f}", "kpi-card-2"),
    (kpi3, "AVERAGE READING SCORE", f"{average_reading:.2f}", "kpi-card-3"),
    (kpi4, "AVERAGE WRITING SCORE", f"{average_writing:.2f}", "kpi-card-4")
]


for column, title, value, card_class in kpi_data:

    with column:

        st.markdown(f"""
        <div class="kpi-card {card_class}">
            <div class="kpi-title">{title}</div>
            <div class="kpi-value">{value}</div>
        </div>
        """, unsafe_allow_html=True)


st.markdown("")


# ==========================================
# EMPTY DATA CHECK
# ==========================================

if filtered_df.empty:

    st.warning("No students match the selected filters.")

    st.stop()


# ==========================================
# CHART COLOUR PALETTE
# ==========================================

chart_colors = [
    "#294C7A",
    "#4267A9",
    "#6489C4",
    "#8EABD4",
    "#AFC5E2",
    "#C1D3EA"
]


def style_chart(fig, height=350):

    fig.update_layout(
        height=height,
        margin=dict(t=30, b=20),
        plot_bgcolor="#FFFFFF",
        paper_bgcolor="#FFFFFF",
        font=dict(
            family="Arial",
            color="#172B4D",
            size=13
        ),
        xaxis=dict(
            tickfont=dict(color="#294C7A"),
            title_font=dict(color="#172B4D"),
            gridcolor="#E4ECF6",
            zerolinecolor="#DCE7F5"
        ),
        yaxis=dict(
            tickfont=dict(color="#294C7A"),
            title_font=dict(color="#172B4D"),
            gridcolor="#E4ECF6",
            zerolinecolor="#DCE7F5"
        ),
        legend=dict(
            font=dict(color="#294C7A")
        )
    )

    return fig


# ==========================================
# CHART 1: AVERAGE SCORE BY SUBJECT
# ==========================================

st.markdown(
    '<div class="section-title">'
    'Academic Performance Overview'
    '</div>',
    unsafe_allow_html=True
)

subject_average = pd.DataFrame({

    "Subject": [
        "Mathematics",
        "Reading",
        "Writing"
    ],

    "Average Score": [
        filtered_df["math score"].mean(),
        filtered_df["reading score"].mean(),
        filtered_df["writing score"].mean()
    ]

})


fig1 = px.bar(
    subject_average,
    x="Subject",
    y="Average Score",
    text_auto=".2f",
    color="Subject",
    color_discrete_sequence=[
        "#294C7A",
        "#6489C4",
        "#AFC5E2"
    ]
)

fig1.update_layout(
    showlegend=False,
    yaxis_range=[0, 100]
)

fig1 = style_chart(fig1)

fig1.update_traces(
    textposition="outside",
    marker_line_width=0,
    textfont=dict(color="#172B4D")
)

st.plotly_chart(
    fig1,
    use_container_width=True
)


# ==========================================
# CHART 2: PERFORMANCE BY GENDER
# ==========================================

st.markdown(
    '<div class="section-title">'
    'Performance by Gender'
    '</div>',
    unsafe_allow_html=True
)

gender_data = filtered_df.groupby("gender")[
    ["math score", "reading score", "writing score"]
].mean().reset_index()


gender_data = gender_data.melt(
    id_vars="gender",
    var_name="Subject",
    value_name="Average Score"
)


gender_data["Subject"] = gender_data["Subject"].map({

    "math score": "Mathematics",
    "reading score": "Reading",
    "writing score": "Writing"

})


fig2 = px.bar(
    gender_data,
    x="gender",
    y="Average Score",
    color="Subject",
    barmode="group",
    text_auto=".2f",
    color_discrete_sequence=[
        "#294C7A",
        "#6489C4",
        "#AFC5E2"
    ],
    labels={
        "gender": "Gender",
        "Average Score": "Average Score"
    }
)

fig2.update_layout(
    yaxis_range=[0, 100]
)

fig2 = style_chart(fig2)

fig2.update_traces(
    textposition="outside",
    textfont=dict(color="#172B4D")
)

st.plotly_chart(
    fig2,
    use_container_width=True
)


# ==========================================
# CHART 3: TEST PREPARATION IMPACT
# ==========================================

st.markdown(
    '<div class="section-title">'
    'Performance by Test Preparation Course'
    '</div>',
    unsafe_allow_html=True
)

preparation_data = filtered_df.groupby(
    "test preparation course"
)[
    ["math score", "reading score", "writing score"]
].mean().reset_index()


preparation_data = preparation_data.melt(
    id_vars="test preparation course",
    var_name="Subject",
    value_name="Average Score"
)


preparation_data["Subject"] = preparation_data["Subject"].map({

    "math score": "Mathematics",
    "reading score": "Reading",
    "writing score": "Writing"

})


fig3 = px.bar(
    preparation_data,
    x="test preparation course",
    y="Average Score",
    color="Subject",
    barmode="group",
    text_auto=".2f",
    color_discrete_sequence=[
        "#294C7A",
        "#6489C4",
        "#AFC5E2"
    ],
    labels={
        "test preparation course": "Test Preparation",
        "Average Score": "Average Score"
    }
)

fig3.update_layout(
    yaxis_range=[0, 100]
)

fig3 = style_chart(fig3)

fig3.update_traces(
    textposition="outside",
    textfont=dict(color="#172B4D")
)

st.plotly_chart(
    fig3,
    use_container_width=True
)


# ==========================================
# CHART 4: PARENTAL EDUCATION LEVEL
# ==========================================

st.markdown(
    '<div class="section-title">'
    'Performance by Parental Education Level'
    '</div>',
    unsafe_allow_html=True
)

parent_data = filtered_df.groupby(
    "parental level of education"
)[
    ["math score", "reading score", "writing score"]
].mean().reset_index()


parent_data = parent_data.melt(
    id_vars="parental level of education",
    var_name="Subject",
    value_name="Average Score"
)


parent_data["Subject"] = parent_data["Subject"].map({

    "math score": "Mathematics",
    "reading score": "Reading",
    "writing score": "Writing"

})


fig4 = px.bar(
    parent_data,
    x="Average Score",
    y="parental level of education",
    color="Subject",
    barmode="group",
    orientation="h",
    color_discrete_sequence=[
        "#294C7A",
        "#6489C4",
        "#AFC5E2"
    ],
    labels={
        "parental level of education": "Parental Education Level",
        "Average Score": "Average Score"
    }
)

fig4.update_layout(
    xaxis_range=[0, 100]
)

fig4 = style_chart(fig4, height=450)

st.plotly_chart(
    fig4,
    use_container_width=True
)


# ==========================================
# CHART 5: MATHEMATICS SCORE DISTRIBUTION
# ==========================================

st.markdown(
    '<div class="section-title">'
    'Mathematics Score Distribution'
    '</div>',
    unsafe_allow_html=True
)

score_bins = list(range(0, 101, 10))


score_labels = [
    "0–9",
    "10–19",
    "20–29",
    "30–39",
    "40–49",
    "50–59",
    "60–69",
    "70–79",
    "80–89",
    "90–100"
]


math_distribution = pd.cut(
    filtered_df["math score"],
    bins=score_bins,
    labels=score_labels,
    include_lowest=True
).value_counts(sort=False).reset_index()


math_distribution.columns = [
    "Score Range",
    "Number of Students"
]


fig5 = px.bar(
    math_distribution,
    x="Score Range",
    y="Number of Students",
    text="Number of Students",
    color_discrete_sequence=["#4267A9"]
)

fig5 = style_chart(fig5)

fig5.update_traces(
    textposition="outside",
    marker_line_width=0,
    textfont=dict(color="#172B4D")
)

st.plotly_chart(
    fig5,
    use_container_width=True
)


# ==========================================
# FOOTER
# ==========================================

st.markdown("---")

st.markdown(
    """
    <div class="footer-text">
        Student Academic Performance Analysis | DSC651
    </div>
    """,
    unsafe_allow_html=True
)
