
# Import required libraries

from pathlib import Path

import pandas as pd
import numpy as np
import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
import plotly.io as pio


# Page configuration

st.set_page_config(
    page_title="Zippto | Night Owl Analytics",
    page_icon="🌙",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --------------------------------------------------
# Aurora Intelligence - Custom Dashboard Styling
# --------------------------------------------------

st.markdown("""
<style>

/* Main application */
.stApp {
    background-color: #0B1026;
    color: #F8FAFC;
}

/* Main content spacing */
.block-container {
    padding-top: 1.5rem;
    padding-bottom: 1.5rem;
    padding-left: 2rem;
    padding-right: 2rem;
    max-width: 1600px;
}

/* Compact vertical spacing */
[data-testid="stVerticalBlock"] {
    gap: 0.8rem;
}

/* Compact section dividers */
hr {
    margin-top: 0.6rem !important;
    margin-bottom: 0.6rem !important;
}

/* Sidebar spacing */
[data-testid="stSidebar"] .stRadio label {
    padding: 4px 2px;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #080C1C;
    border-right: 1px solid #29334D;
}

/* Sidebar navigation */
[data-testid="stSidebar"] .stRadio label {
    padding: 8px 4px;
    border-radius: 8px;
    transition: background-color 0.2s ease;
}

[data-testid="stSidebar"] .stRadio label:hover {
    background-color: rgba(34, 211, 238, 0.08);
}

/* KPI cards */
[data-testid="stMetric"] {
    background-color: #171E38;
    border: 1px solid #29334D;
    border-top: 2px solid #22D3EE;
    border-radius: 12px;
    padding: 20px;
    min-height: 130px;
}

/* KPI labels */
[data-testid="stMetricLabel"] {
    color: #94A3B8;
    font-size: 14px;
    font-weight: 500;
}

/* KPI values */
[data-testid="stMetricValue"] {
    color: #F8FAFC;
    font-weight: 700;
    letter-spacing: -1px;
}

/* Chart containers */
[data-testid="stPlotlyChart"] {
    background-color: #171E38;
    border: 1px solid #29334D;
    border-radius: 12px;
    padding: 0;
    box-sizing: border-box;
}

/* Headings */
h1, h2, h3 {
    color: #F8FAFC;
    letter-spacing: -0.5px;
}

/* Captions */
[data-testid="stCaptionContainer"],
[data-testid="stCaptionContainer"] p {
    color: #94A3B8 !important;
    font-size: 13px;
    opacity: 1;
}

/* Buttons */
.stButton > button,
.stDownloadButton > button {
    background-color: #171E38;
    color: #22D3EE;
    border: 1px solid #22D3EE;
    border-radius: 8px;
    font-weight: 500;
}

/* Button hover */
.stButton > button:hover,
.stDownloadButton > button:hover {
    background-color: rgba(34, 211, 238, 0.12);
    color: #F8FAFC;
    border-color: #22D3EE;
}

/* Dividers */
hr {
    border-color: #29334D;
}

/* Dataframes */
[data-testid="stDataFrame"] {
    border: 1px solid #29334D;
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)

# Project paths

BASE_PATH = Path(__file__).resolve().parent

DATA_PATH = BASE_PATH / "data" / "cleaned"
OUTPUT_PATH = BASE_PATH / "outputs"
SUMMARY_PATH = OUTPUT_PATH / "summaries"
CHART_PATH = OUTPUT_PATH / "charts"


# colour palette

BACKGROUND_COLOR = "#0B1026"
SIDEBAR_COLOR = "#080C1C"
CARD_COLOR = "#171E38"
BORDER_COLOR = "#29334D"

PRIMARY_COLOR = "#22D3EE"
SECONDARY_COLOR = "#A78BFA"
TEXT_COLOR = "#F8FAFC"

DAY_COLOR = "#22D3EE"
NIGHT_COLOR = "#A78BFA"
POSITIVE_COLOR = "#2DD4BF"
NEGATIVE_COLOR = "#FB7185"
NEUTRAL_COLOR = "#94A3B8"
# --------------------------------------------------
# Aurora Intelligence - Plotly Chart Theme
# --------------------------------------------------

pio.templates["aurora"] = go.layout.Template(
    layout=go.Layout(
        paper_bgcolor=CARD_COLOR,
        plot_bgcolor=CARD_COLOR,

        font=dict(
            family="Arial, sans-serif",
            size=13,
            color=TEXT_COLOR
        ),

        title=dict(
            font=dict(
                size=18,
                color=TEXT_COLOR
            )
        ),

        colorway=[
            PRIMARY_COLOR,
            SECONDARY_COLOR,
            POSITIVE_COLOR,
            NEGATIVE_COLOR,
            NEUTRAL_COLOR
        ],

        xaxis=dict(
            gridcolor=BORDER_COLOR,
            linecolor=BORDER_COLOR,
            zerolinecolor=BORDER_COLOR,
            tickfont=dict(color=NEUTRAL_COLOR),
            automargin=True
        ),

        yaxis=dict(
            gridcolor=BORDER_COLOR,
            linecolor=BORDER_COLOR,
            zerolinecolor=BORDER_COLOR,
            tickfont=dict(color=NEUTRAL_COLOR),
            automargin=True
        ),

        legend=dict(
            bgcolor="rgba(0,0,0,0)",
            font=dict(color=TEXT_COLOR)
        ),

        hoverlabel=dict(
            bgcolor=BACKGROUND_COLOR,
            bordercolor=PRIMARY_COLOR,
            font=dict(color=TEXT_COLOR)
        ),

        margin=dict(
            l=45,
            r=25,
            t=60,
            b=45
        )
    )
)

pio.templates.default = "aurora"


# Data loading function

@st.cache_data
def load_summary(filename):
    return pd.read_csv(SUMMARY_PATH / filename)


# Load analytical summaries

try:
    city_adoption = load_summary("city_adoption.csv")

    spending_summary = load_summary(
        "customer_spending.csv"
    )

    delivery_summary = load_summary(
        "delivery_performance.csv"
    )
    delivery_time_summary = load_summary(
        "delivery_time.csv"
    )

    late_delivery_summary = load_summary(
        "late_delivery.csv"
    )
    refund_summary = load_summary(
        "refund_behaviour.csv"
    )

    retention_summary = load_summary(
        "night_cohort_retention.csv"
    )

    break_even_summary = load_summary(
        "break_even_analysis.csv"
    )

    experiment_summary = load_summary(
        "experiment_performance.csv"
    )

    repeat_summary = load_summary(
        "customer_repeat_purchase.csv"
    )

    store_night_summary = load_summary(
        "store_night_profitability.csv"
    )

    experiment_test_summary = load_summary(
        "experiment_statistical_test.csv"
    )

except (FileNotFoundError, pd.errors.ParserError) as error:
    st.error(f"Unable to load analytical data: {error}")
    st.stop()


@st.cache_data
def load_analysis_orders():
    from io import BytesIO
    from urllib.request import Request, urlopen

    local_path = DATA_PATH / "dashboard_orders.csv.gz"

    if local_path.exists():
        df = pd.read_csv(
            local_path,
            compression="gzip"
        )

    else:
        github_token = st.secrets["GITHUB_TOKEN"]

        github_url = (
            "https://api.github.com/repos/"
            "R-D2004/zippto-dashboard-data/"
            "contents/zippto_dashboard.gz?ref=main"
        )

        request = Request(
            github_url,
            headers={
                "Authorization": f"Bearer {github_token}",
                "Accept": "application/vnd.github.raw+json",
                "X-GitHub-Api-Version": "2022-11-28",
                "User-Agent": "Zippto-Night-Owl"
            }
        )

        with urlopen(request, timeout=60) as response:
            compressed_data = response.read()

        df = pd.read_csv(
            BytesIO(compressed_data),
            compression="gzip"
        )

    df["order_date"] = pd.to_datetime(
        df["order_date"]
    )

    df["since_launch"] = (
        df["since_launch"]
        .astype(str)
        .str.lower()
        .eq("true")
    )

    return df

@st.cache_data
def load_enhanced_orders():
    from io import BytesIO
    from urllib.request import Request, urlopen

    local_path = DATA_PATH / "dashboard_enhanced.csv.gz"

    if local_path.exists():
        df = pd.read_csv(
            local_path,
            compression="gzip"
        )

    else:
        github_token = st.secrets["GITHUB_TOKEN"]

        github_url = (
            "https://api.github.com/repos/"
            "R-D2004/zippto-dashboard-data/"
            "contents/zippto_enhanced.gz?ref=main"
        )

        request = Request(
            github_url,
            headers={
                "Authorization": f"Bearer {github_token}",
                "Accept": "application/vnd.github.raw+json",
                "X-GitHub-Api-Version": "2022-11-28",
                "User-Agent": "Zippto-Night-Owl"
            }
        )

        with urlopen(request, timeout=60) as response:
            compressed_data = response.read()

        df = pd.read_csv(
            BytesIO(compressed_data),
            compression="gzip"
        )

    df["order_date"] = pd.to_datetime(
        df["order_date"]
    )

    df["on_time"] = (
        df["on_time"]
        .astype(str)
        .str.lower()
        .eq("true")
    )

    return df

analysis_orders = load_analysis_orders()

launch_orders = analysis_orders[
    analysis_orders["since_launch"]
].copy()

# Helper functions

def format_currency(value):

    sign = "-" if value < 0 else ""
    amount = abs(value)

    if amount >= 100000:
        return f"{sign}₹{amount / 100000:,.2f}L"

    return f"{sign}₹{amount:,.2f}"


# Sidebar navigation - Aurora Intelligence

st.sidebar.markdown("""
<div style="padding: 8px 0 12px 0;">
<div style="font-size: 38px; font-weight: 800; letter-spacing: -2px; color: #F8FAFC;">
<span style="color: #22D3EE;">☾</span> zippto<span style="color: #22D3EE;">.</span>
</div>
<div style="font-size: 12px; font-weight: 600; letter-spacing: 2px; color: #22D3EE; margin-top: 6px;">
NIGHT OWL INTELLIGENCE
</div>
<div style="font-size: 12px; color: #94A3B8; margin-top: 10px;">
Beyond Midnight. Driven by Data.
</div>
</div>
""", unsafe_allow_html=True)

st.sidebar.divider()

st.sidebar.markdown("""
<p style="font-size: 11px; font-weight: 600; letter-spacing: 2px; color: #94A3B8; margin-bottom: 0;">
WORKSPACE
</p>
""", unsafe_allow_html=True)

navigation_icons = {
    "Executive Overview": "▦",
    "Demand & City Performance": "◈",
    "Customer Behaviour": "◎",
    "Delivery Efficiency": "◷",
    "Profitability & Break-Even": "₹",
    "Retention & Refunds": "↻",
    "Free-Delivery Experiment": "⚗",
    "Interactive Performance Explorer": "▦",
    "Business Recommendations": "◇"
}

page = st.sidebar.radio(
    "Navigation",
    list(navigation_icons.keys()),
    format_func=lambda option: (
        f"{navigation_icons[option]}   {option}"
    ),
    label_visibility="collapsed"
)

st.sidebar.divider()

st.sidebar.markdown("""
<div style="background-color: #171E38; border: 1px solid #29334D; border-radius: 10px; padding: 14px;">
<div style="font-size: 10px; letter-spacing: 1.5px; color: #94A3B8;">
ANALYSIS PERIOD
</div>
<div style="font-size: 13px; font-weight: 600; color: #F8FAFC; margin-top: 6px;">
28 Sep – 22 Nov 2026
</div>
<div style="font-size: 12px; color: #22D3EE; margin-top: 6px;">
56 Operating Nights
</div>
</div>

""", unsafe_allow_html=True)


# Main dashboard header 

st.markdown("""
<div style="background: linear-gradient(110deg, #171E38 0%, #10172E 65%, #152B40 100%); border: 1px solid #29334D; border-radius: 14px; padding: 24px 28px; margin-bottom: 8px;">

<div style="font-size: 11px; font-weight: 600; letter-spacing: 3px; color: #22D3EE;">
ZIPPTO / NIGHT OWL INTELLIGENCE
</div>

<div style="font-size: 34px; font-weight: 800; letter-spacing: -1px; color: #F8FAFC; margin-top: 8px;">
Beyond Midnight. <span style="color: #A78BFA;">Driven by Data.</span>
</div>

<div style="font-size: 14px; color: #94A3B8; margin-top: 8px;">
Evaluating demand, operational performance and financial sustainability of night delivery.
</div>

<div style="display: flex; flex-wrap: wrap; gap: 40px; border-top: 1px solid #29334D; margin-top: 20px; padding-top: 16px;">

<div>
<div style="font-size: 23px; font-weight: 700; color: #22D3EE;">4</div>
<div style="font-size: 12px; color: #94A3B8;">Cities Analysed</div>
</div>

<div>
<div style="font-size: 23px; font-weight: 700; color: #22D3EE;">56</div>
<div style="font-size: 12px; color: #94A3B8;">Operating Nights</div>
</div>

<div>
<div style="font-size: 23px; font-weight: 700; color: #22D3EE;">9</div>
<div style="font-size: 12px; color: #94A3B8;">Analytical Modules</div>
</div>

</div>
</div>
""", unsafe_allow_html=True)


# Executive Overview

if page == "Executive Overview":

    st.header("Executive Overview")

    st.caption(
        "Business performance since the Night Owl launch "
        "| 56 operating nights"
    )


    # Calculate executive KPIs

    total_night_orders = city_adoption[
        "night_orders"
    ].sum()

    total_orders = city_adoption[
        "total_orders"
    ].sum()

    night_order_share = (
        total_night_orders / total_orders
    ) * 100

    total_night_cm = store_night_summary[
        "contribution_margin"
    ].sum()

    night_cm_per_order = (
        total_night_cm / total_night_orders
    )

    day_repeat_rate = repeat_summary.loc[
        repeat_summary["order_period"] == "Day",
        "repeat_customer_pct"
    ].iloc[0]

    night_repeat_rate = repeat_summary.loc[
        repeat_summary["order_period"] == "Night",
        "repeat_customer_pct"
    ].iloc[0]

    repeat_rate_difference = (
        night_repeat_rate - day_repeat_rate
    )

    experiment_lift = experiment_test_summary[
        "percentage_lift"
    ].iloc[0]


    # Executive KPI cards

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            label="Total Night Orders",
            value=f"{total_night_orders:,.0f}",
            delta=f"{night_order_share:.2f}% of all orders",
            delta_color="off"
        )

    with col2:
        st.metric(
            label="Night Contribution Margin",
            value=format_currency(total_night_cm),
            delta=f"{night_cm_per_order:.2f} INR per order",
            delta_color="normal"
        )

    with col3:
        st.metric(
            label="Night Repeat Purchase Rate",
            value=f"{night_repeat_rate:.2f}%",
            delta=f"{repeat_rate_difference:.2f} pp vs day"
        )

    with col4:
        st.metric(
            label="Free Delivery Order Lift",
            value=f"{experiment_lift:.2f}%",
            delta="Statistically significant"
            if experiment_test_summary["p_value"].iloc[0] < 0.05
            else "Not statistically significant",
            delta_color="off"
        )

    st.divider()


    # Executive business assessment

    st.subheader("Business Assessment")

    st.warning(
        "Night delivery demonstrates meaningful demand "
        "and strong repeat purchase behaviour, but remains "
        "financially unsustainable under the current "
        "operating cost structure."
    )

    st.markdown(
        "The immediate priority should be improving "
        "city-level unit economics rather than expanding "
        "night delivery across all markets."
    )

    st.divider()


    # City profitability readiness

    st.subheader("City Profitability Readiness")

    st.caption(
        "Current average orders per store per night "
        "compared with the minimum break-even requirement."
    )

    readiness = break_even_summary.copy()

    readiness["break_even_readiness_pct"] = (
        readiness["avg_orders_per_store_night"]
        / readiness["minimum_required_orders"]
    ) * 100

    readiness = readiness.sort_values(
        "break_even_readiness_pct",
        ascending=False
    )

    fig = go.Figure()

    fig.add_trace(
        go.Bar(
            y=readiness["city"],
            x=readiness["avg_orders_per_store_night"],
            name="Current Orders",
            orientation="h",
            marker_color=NIGHT_COLOR,
            text=readiness[
                "avg_orders_per_store_night"
            ].round(2),
            textposition="outside",
            hovertemplate=(
                "%{y}<br>"
                "Current orders: %{x:.2f}"
                "<extra></extra>"
            )
        )
    )

    fig.add_trace(
        go.Bar(
            y=readiness["city"],
            x=readiness["minimum_required_orders"],
            name="Break-Even Requirement",
            orientation="h",
            marker_color="#475569",
            text=readiness["minimum_required_orders"],
            textposition="outside",
            hovertemplate=(
                "%{y}<br>"
                "Required orders: %{x:.0f}"
                "<extra></extra>"
            )
        )
    )

    fig.update_layout(
        template="aurora",
        barmode="group",
        height=360,

        paper_bgcolor=CARD_COLOR,
        plot_bgcolor=CARD_COLOR,

        bargap=0.30,
        bargroupgap=0.12,

        xaxis_title="Orders per Store per Night",
        yaxis_title=None,

        yaxis=dict(
            autorange="reversed",
            showgrid=False
        ),

        xaxis=dict(
            range=[
                0,
                readiness["minimum_required_orders"].max() * 1.25
            ],
            showgrid=True,
            gridcolor=BORDER_COLOR,
            zeroline=False
        ),

        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="center",
            x=0.5
        ),

        margin=dict(
            l=20,
            r=30,
            t=45,
            b=45
        )
    )

    fig.update_traces(
        marker_line_width=0,
        textfont=dict(
            color=TEXT_COLOR,
            size=12
        ),
        cliponaxis=False
    )
    st.plotly_chart(
        fig,
        width="stretch",
        theme=None,
        config={"displaylogo": False}
    )


    # City readiness scorecard

    st.subheader("Break-Even Readiness Scorecard")

    for _, row in readiness.iterrows():

        city = row["city"]

        current_orders = row[
            "avg_orders_per_store_night"
        ]

        required_orders = row[
            "minimum_required_orders"
        ]

        readiness_pct = row[
            "break_even_readiness_pct"
        ]

        col_city, col_progress, col_value = st.columns(
            [1, 4, 1]
        )

        with col_city:
            st.markdown(f"**{city}**")

        with col_progress:
            st.progress(
                float(
                    np.clip(
                        readiness_pct / 100,
                        0,
                        1
                    )
                )
            )

        with col_value:
            st.markdown(
                f"**{readiness_pct:.1f}%**"
            )

        st.caption(
            f"{current_orders:.2f} current orders "
            f"/ {required_orders:.0f} required orders"
        )

    st.divider()


    # Strategic recommendations

    st.subheader("Strategic Decision Framework")

    decision1, decision2, decision3 = st.columns(3)

    with decision1:

        st.success("Bengaluru — OPTIMIZE")

        st.markdown(
            "Closest to break-even. Prioritize targeted "
            "demand growth and operational efficiency."
        )

    with decision2:

        st.warning("Mumbai — CONTINUE CONDITIONALLY")

        st.markdown(
            "Maintain controlled operations while "
            "improving demand and contribution margin."
        )

    with decision3:

        st.error("Hyderabad & Gurugram — REASSESS")

        st.markdown(
            "Reevaluate store coverage, operating costs "
            "and night delivery viability before expansion."
        )

    st.divider()


    # Executive takeaway

    st.subheader("Executive Takeaway")

    st.markdown(
        "**Night Owl has demonstrated customer demand, "
        "but profitability must become the primary "
        "decision criterion before further expansion.**"
    )


# Demand & City Performance

elif page == "Demand & City Performance":

    st.header("Demand & City Performance")

    st.caption(
        "Explore customer demand, city-level adoption "
        "and ordering patterns since the Night Owl launch."
    )

    # Interactive filters

    st.subheader("Explore Demand")

    filter1, filter2 = st.columns(2)

    available_cities = sorted(
        launch_orders["city"].dropna().unique()
    )

    with filter1:

        selected_cities = st.multiselect(
            "Select Cities",
            options=available_cities,
            default=available_cities
        )

    with filter2:

        selected_period = st.selectbox(
            "Order Period",
            ["All Orders", "Day", "Night"]
        )

    city_filtered_orders = launch_orders[
        launch_orders["city"].isin(selected_cities)
    ].copy()

    filtered_orders = city_filtered_orders.copy()

    if selected_period != "All Orders":

        filtered_orders = filtered_orders[
            filtered_orders["order_period"] == selected_period
        ]

    if filtered_orders.empty:

        st.warning(
            "No orders available for the selected filters."
        )

        st.stop()

    # Dynamic KPI calculations

    total_orders = len(filtered_orders)

    total_net_gmv = filtered_orders["net_gmv"].sum()

    unique_customers = (
        filtered_orders["customer_id"].nunique()
    )

    average_order_value = (
        filtered_orders["gmv"].mean()
    )

    kpi1, kpi2, kpi3, kpi4 = st.columns(4)

    kpi1.metric(
        "Total Orders",
        f"{total_orders:,}",
        border=True
    )

    kpi2.metric(
        "Net GMV",
        format_currency(total_net_gmv),
        border=True
    )

    kpi3.metric(
        "Unique Customers",
        f"{unique_customers:,}",
        border=True
    )

    kpi4.metric(
        "Average Order Value",
        f"₹{average_order_value:,.2f}",
        border=True
    )

    st.divider()

    # Weekly order volume

    st.subheader("Weekly Order Volume")

    weekly_demand = (
        filtered_orders.groupby(
            [
                pd.Grouper(
                    key="order_date",
                    freq="W-MON",
                    closed="left",
                    label="left"
                ),
                "order_period"
            ]
        )
        .size()
        .reset_index(name="total_orders")
    )

    weekly_fig = px.line(
        weekly_demand,
        x="order_date",
        y="total_orders",
        color="order_period",
        markers=True,
        color_discrete_map={
            "Day": DAY_COLOR,
            "Night": NIGHT_COLOR
        },
        labels={
            "order_date": "Week Starting",
            "total_orders": "Total Orders",
            "order_period": "Order Period"
        }
    )

    weekly_fig.update_layout(
        template="aurora",
        height=400,
        hovermode="x unified",
        legend_title_text=""
    )

    st.plotly_chart(
        weekly_fig,
        use_container_width=True
    )

    st.divider()

    # Hourly demand distribution

    st.subheader("Hourly Demand Distribution")

    hourly_demand = (
        filtered_orders.groupby(
            ["order_hour", "order_period"]
        )
        .size()
        .reset_index(name="total_orders")
    )

    hourly_fig = px.bar(
        hourly_demand,
        x="order_hour",
        y="total_orders",
        color="order_period",
        color_discrete_map={
            "Day": DAY_COLOR,
            "Night": NIGHT_COLOR
        },
        labels={
            "order_hour": "Hour of Day (IST)",
            "total_orders": "Total Orders",
            "order_period": "Order Period"
        }
    )

    hourly_fig.update_layout(
        template="aurora",
        height=400,
        legend_title_text=""
    )

    hourly_fig.update_xaxes(
        tickmode="linear",
        dtick=1,
        range=[-0.5, 23.5]
    )

    st.plotly_chart(
        hourly_fig,
        use_container_width=True
    )

    peak_hour = int(
        hourly_demand.groupby("order_hour")[
            "total_orders"
        ].sum().idxmax()
    )

    st.markdown(
        f"**Demand Insight:** Peak ordering hour "
        f"for the selected filters is "
        f"{peak_hour:02d}:00–"
        f"{(peak_hour + 1) % 24:02d}:00 IST."
    )

    st.divider()

    # City-level performance

    st.subheader("City-Level Performance")

    chart1, chart2 = st.columns(2)

    with chart1:

        city_gmv = (
            filtered_orders.groupby("city")
            ["net_gmv"]
            .sum()
            .reset_index()
            .sort_values(
                "net_gmv",
                ascending=True
            )
        )

        gmv_fig = px.bar(
            city_gmv,
            x="net_gmv",
            y="city",
            orientation="h",
            title="Net GMV by City",
            color_discrete_sequence=[NIGHT_COLOR],
            labels={
                "net_gmv": "Net GMV (INR)",
                "city": "City"
            }
        )

        gmv_fig.update_layout(
            template="aurora",
            height=350
        )

        st.plotly_chart(
            gmv_fig,
            use_container_width=True
        )

    with chart2:

        selected_city_adoption = city_adoption[
            city_adoption["city"].isin(selected_cities)
        ].sort_values(
            "night_adoption_pct",
            ascending=True
        )

        adoption_fig = px.bar(
            selected_city_adoption,
            x="night_adoption_pct",
            y="city",
            orientation="h",
            title="Night Delivery Adoption by City",
            color_discrete_sequence=[NIGHT_COLOR],
            text="night_adoption_pct",
            labels={
                "night_adoption_pct": "Night Adoption (%)",
                "city": "City"
            }
        )

        adoption_fig.update_traces(
            texttemplate="%{text:.2f}%",
            textposition="outside",
            cliponaxis=False
        )

        adoption_fig.update_layout(
            template="aurora",
            height=350
        )

        adoption_fig.update_xaxes(
            range=[
                0,
                selected_city_adoption[
                    "night_adoption_pct"
                ].max() * 1.25
            ]
        )

        st.plotly_chart(
            adoption_fig,
            use_container_width=True
        )

        st.caption(
            "Adoption uses both day and night orders "
            "regardless of the selected order period."
        )

    st.divider()

    # Interactive demand heatmap

    st.subheader("Demand Intelligence Heatmap")

    st.caption(
        "Identify high-demand hours across cities "
        "to support staffing and rider allocation."
    )

    demand_heatmap = pd.crosstab(
        filtered_orders["city"],
        filtered_orders["order_hour"]
    ).reindex(
        index=selected_cities,
        columns=range(24),
        fill_value=0
    )

    heatmap_fig = px.imshow(
        demand_heatmap,
        aspect="auto",
        color_continuous_scale=[
            "#EEF2FF",
            "#818CF8",
            "#4338CA"
        ],
        labels={
            "x": "Hour of Day (IST)",
            "y": "City",
            "color": "Orders"
        }
    )

    heatmap_fig.update_layout(
        template="aurora",
        height=350
    )

    heatmap_fig.update_xaxes(
        tickmode="linear",
        dtick=1
    )

    st.plotly_chart(
        heatmap_fig,
        use_container_width=True
    )

    st.divider()

    # Dynamic city performance table

    st.subheader("City Performance Summary")

    city_performance = (
        filtered_orders.groupby("city")
        .agg(
            total_orders=("order_id", "count"),
            unique_customers=("customer_id", "nunique"),
            net_gmv=("net_gmv", "sum"),
            average_order_value=("gmv", "mean")
        )
        .reset_index()
        .sort_values(
            "total_orders",
            ascending=False
        )
    )

    st.dataframe(
        city_performance.round(2),
        use_container_width=True,
        hide_index=True
    )

    st.download_button(
        label="Download Filtered City Performance",
        data=city_performance.to_csv(index=False),
        file_name="filtered_city_performance.csv",
        mime="text/csv"
    )


# Customer Behaviour

elif page == "Customer Behaviour":

    st.header("Customer Behaviour")

    st.caption(
        "Understanding customer spending, purchase "
        "frequency and repeat purchase behaviour."
    )

    # Load customer analysis datasets

    spending = load_summary("customer_spending.csv")

    repeat = load_summary("customer_repeat_purchase.csv")

    distribution = load_summary(
        "order_value_distribution.csv"
    )

    outliers = load_summary(
        "order_value_outliers.csv"
    )

    period_colors = {
        "Day": DAY_COLOR,
        "Night": NIGHT_COLOR
    }

    day_spending = spending.loc[
        spending["order_period"] == "Day"
    ].iloc[0]

    night_spending = spending.loc[
        spending["order_period"] == "Night"
    ].iloc[0]

    day_repeat = repeat.loc[
        repeat["order_period"] == "Day"
    ].iloc[0]

    night_repeat = repeat.loc[
        repeat["order_period"] == "Night"
    ].iloc[0]

    day_aov = day_spending["average_order_value"]

    night_aov = night_spending["average_order_value"]

    spending_gap = (
        (night_aov - day_aov) / day_aov
    ) * 100

    repeat_gap = (
        night_repeat["repeat_customer_pct"]
        - day_repeat["repeat_customer_pct"]
    )

    # Customer behaviour KPIs

    kpi1, kpi2, kpi3, kpi4 = st.columns(4)

    kpi1.metric(
        "Day Average Order Value",
        f"₹{day_aov:,.2f}"
    )

    kpi2.metric(
        "Night Average Order Value",
        f"₹{night_aov:,.2f}"
    )

    kpi3.metric(
        "Night Spending Gap",
        f"{spending_gap:.2f}%",
        delta=f"₹{night_aov - day_aov:,.2f} vs day"
    )

    kpi4.metric(
        "Night Repeat Purchase Rate",
        f"{night_repeat['repeat_customer_pct']:.2f}%",
        delta=f"{repeat_gap:.2f} pp vs day"
    )

    st.divider()

    # Customer spending comparison

    st.subheader("Customer Spending Intelligence")

    st.caption(
        "Compare typical customer spending across "
        "day and night delivery periods."
    )

    spending_long = spending.melt(
        id_vars="order_period",
        value_vars=[
            "average_order_value",
            "median_order_value"
        ],
        var_name="metric",
        value_name="order_value"
    )

    spending_long["metric"] = (
        spending_long["metric"].map({
            "average_order_value": "Average Order Value",
            "median_order_value": "Median Order Value"
        })
    )

    fig_spending = px.bar(
        spending_long,
        x="metric",
        y="order_value",
        color="order_period",
        barmode="group",
        color_discrete_map=period_colors,
        category_orders={
            "order_period": ["Day", "Night"]
        },
        text_auto=".2f",
        labels={
            "metric": "",
            "order_value": "Order Value (INR)",
            "order_period": "Order Period"
        }
    )

    fig_spending.update_layout(
        template="aurora",
        height=360,
        legend_title_text="",
        bargap=0.35,
        bargroupgap=0.12,
        margin=dict(l=30, r=25, t=40, b=30)
    )

    fig_spending.update_yaxes(
        range=[0, day_aov * 1.25],
        tickprefix="₹"
    )

    fig_spending.update_traces(
        textposition="outside",
        marker_line_width=0,
        cliponaxis=False
    )

    st.plotly_chart(
        fig_spending,
        width="stretch",
        theme=None,
        config={"displaylogo": False}
    )

    st.info(
        f"Night orders have an average order value "
        f"{abs(spending_gap):.2f}% lower than day orders. "
        "Lower basket values may constrain revenue "
        "and contribution margin per order."
    )

    st.divider()

    # Order value distribution

    st.subheader("Order Value Distribution")

    st.caption(
        "Explore the median, quartiles and variability "
        "of customer order values."
    )

    distribution_col1, distribution_col2 = st.columns(
        [3, 1]
    )

    with distribution_col2:

        show_outliers = st.checkbox(
            "Show outlier points",
            value=False
        )

    with distribution_col1:

        distribution_period = st.selectbox(
            "Select order period",
            ["Both Periods", "Day", "Night"]
        )

    distribution_orders = launch_orders.copy()

    if distribution_period != "Both Periods":

        distribution_orders = distribution_orders[
            distribution_orders["order_period"]
            == distribution_period
        ]

    fig_distribution = px.box(
        distribution_orders,
        x="order_period",
        y="gmv",
        color="order_period",
        color_discrete_map=period_colors,
        category_orders={
            "order_period": ["Day", "Night"]
        },
        points="outliers" if show_outliers else False,
        labels={
            "order_period": "Order Period",
            "gmv": "Order Value (INR)"
        }
    )

    fig_distribution.update_layout(
        template="aurora",
        height=390,
        showlegend=False,
        margin=dict(l=30, r=25, t=25, b=30)
    )

    fig_distribution.update_yaxes(
        tickprefix="₹"
    )

    st.plotly_chart(
        fig_distribution,
        width="stretch",
        theme=None,
        config={"displaylogo": False}
    )

    st.caption(
        "Box plots use gross order value. "
        "Outliers are identified using the "
        "1.5 × IQR method."
    )

    st.divider()

    # Repeat purchase behaviour

    st.subheader("Customer Loyalty & Purchase Frequency")

    st.caption(
        "Repeat customers are customers who placed "
        "more than one order within the same order period."
    )

    loyalty_col1, loyalty_col2 = st.columns(2)

    with loyalty_col1:

        repeat_long = repeat.melt(
            id_vars="order_period",
            value_vars=[
                "repeat_customer_pct",
                "one_time_customer_pct"
            ],
            var_name="customer_type",
            value_name="percentage"
        )

        repeat_long["customer_type"] = (
            repeat_long["customer_type"].map({
                "repeat_customer_pct": "Repeat Customers",
                "one_time_customer_pct": "One-Time Customers"
            })
        )

        fig_repeat = px.bar(
            repeat_long,
            x="order_period",
            y="percentage",
            color="customer_type",
            barmode="stack",
            color_discrete_map={
                "Repeat Customers": POSITIVE_COLOR,
                "One-Time Customers": NEUTRAL_COLOR
            },
            category_orders={
                "order_period": ["Day", "Night"]
            },
            text_auto=".1f",
            title="Repeat Purchase Behaviour",
            labels={
                "order_period": "",
                "percentage": "Customers (%)",
                "customer_type": ""
            }
        )

        fig_repeat.update_layout(
            template="aurora",
            height=360,
            legend=dict(
                orientation="h",
                y=-0.18
            ),
            margin=dict(l=25, r=20, t=50, b=65)
        )

        fig_repeat.update_yaxes(
            range=[0, 100],
            ticksuffix="%"
        )

        fig_repeat.update_traces(
            texttemplate="%{y:.1f}%",
            textposition="inside",
            marker_line_width=0
        )

        st.plotly_chart(
            fig_repeat,
            width="stretch",
            theme=None,
            config={"displaylogo": False}
        )

    with loyalty_col2:

        fig_frequency = px.bar(
            repeat,
            x="order_period",
            y="avg_orders_per_customer",
            color="order_period",
            color_discrete_map=period_colors,
            category_orders={
                "order_period": ["Day", "Night"]
            },
            text_auto=".2f",
            title="Average Orders per Customer",
            labels={
                "order_period": "",
                "avg_orders_per_customer": "Orders per Customer"
            }
        )

        fig_frequency.update_layout(
            template="aurora",
            height=360,
            showlegend=False,
            bargap=0.50,
            margin=dict(l=25, r=20, t=50, b=40)
        )

        fig_frequency.update_yaxes(
            range=[
                0,
                repeat["avg_orders_per_customer"].max()
                * 1.25
            ]
        )

        fig_frequency.update_traces(
            textposition="outside",
            marker_line_width=0,
            cliponaxis=False
        )

        st.plotly_chart(
            fig_frequency,
            width="stretch",
            theme=None,
            config={"displaylogo": False}
        )

    st.success(
        f"Night customers have a repeat purchase rate "
        f"{repeat_gap:.2f} percentage points higher "
        "than daytime customers."
    )

    st.caption(
        "Customers may appear in both day and night "
        "segments. These groups are not mutually exclusive. "
        "Repeat purchase rate is not a cohort retention rate."
    )

    st.divider()

    # Order value outlier analysis

    st.subheader("Order Value Outlier Analysis")

    st.caption(
        "Assess the prevalence of unusually high or "
        "low order values using the IQR method."
    )

    day_outliers = outliers.loc[
        outliers["order_period"] == "Day"
    ].iloc[0]

    night_outliers = outliers.loc[
        outliers["order_period"] == "Night"
    ].iloc[0]

    outlier_col1, outlier_col2 = st.columns(2)

    outlier_col1.metric(
        "Day Outlier Rate",
        f"{day_outliers['outlier_pct']:.2f}%"
    )

    outlier_col2.metric(
        "Night Outlier Rate",
        f"{night_outliers['outlier_pct']:.2f}%"
    )

    fig_outliers = px.bar(
        outliers,
        x="outlier_pct",
        y="order_period",
        color="order_period",
        orientation="h",
        color_discrete_map=period_colors,
        category_orders={
            "order_period": ["Day", "Night"]
        },
        text_auto=".2f",
        labels={
            "outlier_pct": "Outlier Rate (%)",
            "order_period": ""
        }
    )

    fig_outliers.update_layout(
        template="aurora",
        height=250,
        showlegend=False,
        bargap=0.50,
        margin=dict(l=40, r=35, t=20, b=40)
    )

    fig_outliers.update_xaxes(
        range=[
            0,
            outliers["outlier_pct"].max() * 1.30
        ],
        ticksuffix="%"
    )

    fig_outliers.update_traces(
        texttemplate="%{x:.2f}%",
        textposition="outside",
        marker_line_width=0,
        cliponaxis=False
    )

    st.plotly_chart(
        fig_outliers,
        width="stretch",
        theme=None,
        config={"displaylogo": False}
    )

    st.caption(
        "An outlier is not necessarily an erroneous "
        "transaction. Legitimate high-value purchases "
        "should not be automatically removed."
    )

    st.divider()

    # Customer behaviour summary

    st.subheader("Customer Behaviour Summary")

    customer_summary = spending.merge(
        repeat[
            [
                "order_period",
                "unique_customers",
                "repeat_customers",
                "repeat_customer_pct",
                "avg_orders_per_customer"
            ]
        ],
        on="order_period"
    )

    customer_summary = customer_summary.merge(
        outliers[
            [
                "order_period",
                "outlier_orders",
                "outlier_pct"
            ]
        ],
        on="order_period"
    )

    customer_display = customer_summary[
        [
            "order_period",
            "total_orders",
            "unique_customers",
            "average_order_value",
            "median_order_value",
            "repeat_customer_pct",
            "avg_orders_per_customer",
            "outlier_pct"
        ]
    ]

    st.dataframe(
        customer_display,
        hide_index=True,
        width="stretch",
        column_config={
            "order_period": "Order Period",
            "total_orders": st.column_config.NumberColumn(
                "Total Orders",
                format="%d"
            ),
            "unique_customers": st.column_config.NumberColumn(
                "Unique Customers",
                format="%d"
            ),
            "average_order_value": st.column_config.NumberColumn(
                "Average Order Value",
                format="₹%.2f"
            ),
            "median_order_value": st.column_config.NumberColumn(
                "Median Order Value",
                format="₹%.2f"
            ),
            "repeat_customer_pct": st.column_config.NumberColumn(
                "Repeat Purchase Rate",
                format="%.2f%%"
            ),
            "avg_orders_per_customer": st.column_config.NumberColumn(
                "Orders per Customer",
                format="%.2f"
            ),
            "outlier_pct": st.column_config.NumberColumn(
                "Outlier Rate",
                format="%.2f%%"
            )
        }
    )

    st.download_button(
        label="Download Customer Behaviour Summary",
        data=customer_summary.to_csv(index=False),
        file_name="customer_behaviour_summary.csv",
        mime="text/csv"
    )

    st.divider()

    # Business interpretation

    st.subheader("Strategic Customer Insights")

    insight_col1, insight_col2 = st.columns(2)

    with insight_col1:

        st.markdown("#### Customer Opportunity")

        st.markdown(
            """
            - Strong repeat purchase behaviour indicates
              recurring demand for night delivery.
            - Existing night customers represent an
              opportunity for targeted engagement.
            - Personalised recommendations may encourage
              additional purchases.
            """
        )

    with insight_col2:

        st.markdown("#### Revenue Opportunity")

        st.markdown(
            """
            - Lower night basket values constrain
              revenue potential.
            - Product bundles and minimum basket
              incentives could increase order value.
            - Promotions should be evaluated against
              contribution margin, not order volume alone.
            """
        )

    st.info(
        "Strategic recommendation: Test targeted "
        "basket-building incentives for existing night "
        "customers while monitoring incremental "
        "contribution margin."
    )


# Delivery Efficiency

elif page == "Delivery Efficiency":

    st.header("Delivery Efficiency")

    st.caption(
        "Evaluating delivery reliability, service-level "
        "performance and operational efficiency."
    )

    day_delivery = delivery_summary.loc[
        delivery_summary["order_period"] == "Day"
    ].iloc[0]

    night_delivery = delivery_summary.loc[
        delivery_summary["order_period"] == "Night"
    ].iloc[0]

    on_time_gap = (
        night_delivery["on_time_pct"]
        - day_delivery["on_time_pct"]
    )

    late_rate_gap = (
        night_delivery["late_pct"]
        - day_delivery["late_pct"]
    )

    # Delivery KPI cards

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Day On-Time Rate",
        f"{day_delivery['on_time_pct']:.2f}%"
    )

    col2.metric(
        "Night On-Time Rate",
        f"{night_delivery['on_time_pct']:.2f}%",
        delta=f"{on_time_gap:.2f} pp vs day"
    )

    col3.metric(
        "Night Late Delivery Rate",
        f"{night_delivery['late_pct']:.2f}%",
        delta=f"{late_rate_gap:.2f} pp vs day",
        delta_color="inverse"
    )

    col4.metric(
        "Night Average Delivery Time",
        f"{night_delivery['avg_delivered_minutes']:.2f} min"
    )

    st.divider()

    # On-time delivery performance

    st.subheader("Service-Level Performance")

    st.caption(
        "Compare the proportion of orders delivered "
        "within their promised delivery time."
    )

    fig = go.Figure()

    fig.add_trace(
        go.Bar(
            x=delivery_summary["order_period"],
            y=delivery_summary["on_time_pct"],
            name="On-Time Deliveries",
            marker_color=POSITIVE_COLOR,
            text=delivery_summary["on_time_pct"].round(2),
            texttemplate="%{text:.2f}%",
            textposition="inside"
        )
    )

    fig.add_trace(
        go.Bar(
            x=delivery_summary["order_period"],
            y=delivery_summary["late_pct"],
            name="Late Deliveries",
            marker_color=NEGATIVE_COLOR,
            text=delivery_summary["late_pct"].round(2),
            texttemplate="%{text:.2f}%",
            textposition="inside"
        )
    )

    fig.update_layout(
        template="aurora",
        barmode="stack",
        height=350,
        paper_bgcolor=CARD_COLOR,
        plot_bgcolor=CARD_COLOR,
        yaxis_title="Delivery Performance (%)",
        yaxis=dict(
            range=[0, 100],
            ticksuffix="%"
        ),
        legend=dict(
            orientation="h",
            y=-0.15
        ),
        margin=dict(l=30, r=30, t=30, b=60)
    )

    st.plotly_chart(fig, width="stretch")

    st.success(
        f"Night delivery achieves an on-time rate "
        f"{on_time_gap:.2f} percentage points higher "
        f"than daytime delivery."
    )

    st.divider()

    # Promised vs actual delivery time

    st.subheader("Promised vs Actual Delivery Time")

    st.caption(
        "Evaluate delivery speed relative to "
        "customer-facing service commitments."
    )

    fig = go.Figure()

    fig.add_trace(
        go.Bar(
            x=delivery_time_summary["order_period"],
            y=delivery_time_summary["avg_promised_minutes"],
            name="Promised Time",
            marker_color=NEUTRAL_COLOR,
            text=delivery_time_summary[
                "avg_promised_minutes"
            ].round(2),
            textposition="outside"
        )
    )

    fig.add_trace(
        go.Bar(
            x=delivery_time_summary["order_period"],
            y=delivery_time_summary["avg_delivered_minutes"],
            name="Actual Delivery Time",
            marker_color=DAY_COLOR,
            text=delivery_time_summary[
                "avg_delivered_minutes"
            ].round(2),
            textposition="outside"
        )
    )

    fig.update_layout(
        template="aurora",
        barmode="group",
        height=350,
        paper_bgcolor=CARD_COLOR,
        plot_bgcolor=CARD_COLOR,
        yaxis_title="Delivery Time (Minutes)",
        yaxis=dict(range=[0, 18]),
        legend=dict(
            orientation="h",
            y=1.12
        ),
        margin=dict(l=30, r=30, t=60, b=30)
    )

    st.plotly_chart(fig, width="stretch")

    st.warning(
        "A higher on-time delivery rate does not necessarily "
        "indicate faster delivery. Night orders have a "
        "15-minute delivery promise compared with "
        "10 minutes during the day."
    )

    st.divider()

    # Late delivery analysis

    st.subheader("Late Delivery Intelligence")

    st.caption(
        "Assess the severity of delays among orders "
        "that exceeded their promised delivery time."
    )

    day_late = late_delivery_summary.loc[
        late_delivery_summary["order_period"] == "Day"
    ].iloc[0]

    night_late = late_delivery_summary.loc[
        late_delivery_summary["order_period"] == "Night"
    ].iloc[0]

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Night Late Orders",
        f"{int(night_late['late_orders']):,}"
    )

    col2.metric(
        "Average Night Delay",
        f"{night_late['avg_late_minutes']:.2f} min"
    )

    col3.metric(
        "Maximum Night Delay",
        f"{night_late['max_late_minutes']:.0f} min"
    )

    fig = go.Figure()

    delay_metrics = [
        "Average Delay",
        "Median Delay",
        "Maximum Delay"
    ]

    fig.add_trace(
        go.Bar(
            x=delay_metrics,
            y=[
                day_late["avg_late_minutes"],
                day_late["median_late_minutes"],
                day_late["max_late_minutes"]
            ],
            name="Day",
            marker_color=DAY_COLOR,
            texttemplate="%{y:.2f}",
            textposition="outside"
        )
    )

    fig.add_trace(
        go.Bar(
            x=delay_metrics,
            y=[
                night_late["avg_late_minutes"],
                night_late["median_late_minutes"],
                night_late["max_late_minutes"]
            ],
            name="Night",
            marker_color=NIGHT_COLOR,
            texttemplate="%{y:.2f}",
            textposition="outside"
        )
    )

    fig.update_layout(
        template="aurora",
        barmode="group",
        height=350,
        paper_bgcolor=CARD_COLOR,
        plot_bgcolor=CARD_COLOR,
        yaxis_title="Delay (Minutes)",
        yaxis=dict(range=[0, 18]),
        margin=dict(l=30, r=30, t=40, b=30)
    )

    st.plotly_chart(fig, width="stretch")

    st.divider()

    # Interactive city-level delivery analysis

    st.subheader("City-Level Delivery Intelligence")

    st.caption(
        "Explore delivery reliability across individual markets."
    )

    col1, col2 = st.columns(2)

    with col1:

        delivery_cities = sorted(
            launch_orders["city"].dropna().unique()
        )

        selected_delivery_cities = st.multiselect(
            "Select Cities",
            options=delivery_cities,
            default=delivery_cities,
            key="delivery_city_filter"
        )

    with col2:

        delivery_period = st.selectbox(
            "Order Period",
            ["Both Periods", "Day", "Night"],
            key="delivery_period_filter"
        )

    filtered_delivery = launch_orders[
        launch_orders["city"].isin(
            selected_delivery_cities
        )
    ].copy()

    if delivery_period != "Both Periods":

        filtered_delivery = filtered_delivery[
            filtered_delivery["order_period"]
            == delivery_period
        ]

    if filtered_delivery.empty:

        st.warning(
            "Select at least one city with available orders."
        )

    else:

        filtered_delivery["on_time_flag"] = (
            filtered_delivery["on_time"]
            .astype(str)
            .str.lower()
            .isin(["true", "1", "1.0"])
        )

        city_delivery = (
            filtered_delivery
            .groupby(["city", "order_period"])
            .agg(
                total_orders=("order_id", "count"),
                on_time_orders=("on_time_flag", "sum"),
                avg_delivery_minutes=(
                    "delivered_minutes", "mean"
                ),
                avg_promised_minutes=(
                    "promised_minutes", "mean"
                )
            )
            .reset_index()
        )

        city_delivery["on_time_pct"] = (
            city_delivery["on_time_orders"]
            / city_delivery["total_orders"]
        ) * 100

        city_delivery["late_pct"] = (
            100 - city_delivery["on_time_pct"]
        )

        fig = px.bar(
            city_delivery,
            x="city",
            y="on_time_pct",
            color="order_period",
            barmode="group",
            text_auto=".2f",
            color_discrete_map={
                "Day": DAY_COLOR,
                "Night": NIGHT_COLOR
            },
            labels={
                "city": "City",
                "on_time_pct": "On-Time Rate (%)",
                "order_period": "Order Period"
            }
        )

        fig.update_layout(
            template="aurora",
            height=350,
            paper_bgcolor=CARD_COLOR,
            plot_bgcolor=CARD_COLOR,
            yaxis=dict(
                range=[0, 110],
                ticksuffix="%"
            ),
            margin=dict(l=30, r=30, t=30, b=30)
        )

        fig.update_traces(
            textposition="outside",
            texttemplate="%{y:.2f}%"
        )

        st.plotly_chart(fig, width="stretch")

        # Delivery delay distribution

        st.subheader("Delivery Delay Distribution")

        filtered_delivery["delay_minutes"] = (
            filtered_delivery["delivered_minutes"]
            - filtered_delivery["promised_minutes"]
        )

        fig = px.histogram(
            filtered_delivery,
            x="delay_minutes",
            color="order_period",
            barmode="overlay",
            opacity=0.70,
            nbins=40,
            color_discrete_map={
                "Day": DAY_COLOR,
                "Night": NIGHT_COLOR
            },
            labels={
                "delay_minutes": "Delivery Delay (Minutes)",
                "order_period": "Order Period"
            }
        )

        fig.add_vline(
            x=0,
            line_dash="dash",
            line_color=TEXT_COLOR,
            annotation_text="Promised Time"
        )

        fig.update_layout(
            template="aurora",
            height=350,
            paper_bgcolor=CARD_COLOR,
            plot_bgcolor=CARD_COLOR,
            yaxis_title="Number of Orders",
            margin=dict(l=30, r=30, t=30, b=30)
        )

        st.plotly_chart(fig, width="stretch")

        st.caption(
            "Negative values indicate early deliveries. "
            "Positive values indicate late deliveries."
        )

        st.divider()

        # Delivery performance summary

        st.subheader("City Delivery Performance Summary")

        delivery_table = city_delivery.rename(
            columns={
                "city": "City",
                "order_period": "Order Period",
                "total_orders": "Total Orders",
                "on_time_orders": "On-Time Orders",
                "avg_delivery_minutes": "Actual Time (min)",
                "avg_promised_minutes": "Promised Time (min)",
                "on_time_pct": "On-Time Rate (%)",
                "late_pct": "Late Rate (%)"
            }
        )

        st.dataframe(
            delivery_table.round(2),
            hide_index=True,
            width="stretch"
        )

        st.download_button(
            label="Download Delivery Performance Summary",
            data=delivery_table.round(2).to_csv(index=False),
            file_name="delivery_performance_summary.csv",
            mime="text/csv"
        )

    st.divider()

    # Strategic operational insights

    st.subheader("Strategic Operational Insights")

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("### Operational Strengths")

        st.markdown(
            "- Higher night-time service-level compliance.\n"
            "- Lower proportion of late night orders.\n"
            "- Lower average delay among late night orders."
        )

    with col2:

        st.markdown("### Improvement Opportunities")

        st.markdown(
            "- Evaluate performance against comparable "
            "delivery-time targets.\n"
            "- Align rider allocation with hourly demand.\n"
            "- Investigate city-level operational bottlenecks."
        )

    st.info(
        "Strategic recommendation: Optimise rider allocation "
        "and delivery efficiency before expanding night "
        "operations. Evaluate service reliability alongside "
        "operating costs and contribution margin."
    )


# Profitability & Break-Even

elif page == "Profitability & Break-Even":

    st.header("Profitability & Break-Even")

    st.caption(
        "Evaluating financial sustainability, unit economics "
        "and break-even requirements for night delivery."
    )

    # Financial performance calculations

    total_night_orders = store_night_summary[
        "night_orders"
    ].sum()

    total_contribution = store_night_summary[
        "contribution_margin"
    ].sum()

    total_store_cost = store_night_summary[
        "night_store_cost"
    ].sum()

    total_before_fixed_cost = store_night_summary[
        "cm_before_store_cost"
    ].sum()

    contribution_per_order = (
        total_contribution / total_night_orders
    )

    # Financial KPI cards

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Night Contribution Margin",
        format_currency(total_contribution)
    )

    col2.metric(
        "Contribution per Order",
        format_currency(contribution_per_order)
    )

    col3.metric(
        "Total Fixed Operating Cost",
        format_currency(total_store_cost)
    )

    col4.metric(
        "Contribution Before Fixed Costs",
        format_currency(total_before_fixed_cost)
    )

    st.warning(
        "Night delivery generates positive contribution "
        "before fixed store operating costs, but current "
        "order volumes are insufficient to cover those costs."
    )

    st.divider()

    # City profitability comparison

    st.subheader("City Profitability Intelligence")

    st.caption(
        "Compare the financial performance of night "
        "delivery operations across all four cities."
    )

    city_profit = break_even_summary.sort_values(
        "total_contribution_margin",
        ascending=False
    ).copy()

    fig = go.Figure()

    fig.add_trace(
        go.Bar(
            x=city_profit["city"],
            y=city_profit["total_contribution_margin"],
            marker_color=[
                POSITIVE_COLOR if value >= 0
                else NEGATIVE_COLOR
                for value in city_profit[
                    "total_contribution_margin"
                ]
            ],
            text=[
                format_currency(value)
                for value in city_profit[
                    "total_contribution_margin"
                ]
            ],
            textposition="outside",
            hovertemplate=(
                "%{x}<br>"
                "Contribution Margin: ₹%{y:,.2f}"
                "<extra></extra>"
            )
        )
    )

    fig.update_layout(
        template="aurora",
        height=380,
        paper_bgcolor=CARD_COLOR,
        plot_bgcolor=CARD_COLOR,
        xaxis_title=None,
        yaxis_title="Contribution Margin (INR)",
        yaxis=dict(
            tickprefix="₹",
            gridcolor=BORDER_COLOR,
            range=[
                min(
                    city_profit[
                        "total_contribution_margin"
                    ].min() * 1.25,
                    0
                ),
                max(
                    city_profit[
                        "total_contribution_margin"
                    ].max() * 1.25,
                    0
                )
            ]
        ),
        margin=dict(l=30, r=30, t=30, b=40)
    )

    fig.update_traces(
        marker_line_width=0,
        cliponaxis=False
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.info(
        "Bengaluru is the closest market to break-even. "
        "Hyderabad and Gurugram account for the majority "
        "of night delivery contribution losses."
    )

    st.divider()

    # Operating cost breakdown

    st.subheader("Night Operating Cost Structure")

    st.caption(
        "Understand the major cost components affecting "
        "night delivery profitability."
    )

    total_rider_cost = store_night_summary[
        "rider_cost"
    ].sum()

    total_packaging_cost = store_night_summary[
        "packaging_cost"
    ].sum()

    total_net_revenue = store_night_summary[
        "net_revenue"
    ].sum()

    cost_breakdown = pd.DataFrame({
        "Cost Component": [
            "Fixed Store Cost",
            "Rider Cost",
            "Packaging Cost"
        ],
        "Amount": [
            total_store_cost,
            total_rider_cost,
            total_packaging_cost
        ]
    })

    col1, col2 = st.columns(2)

    with col1:

        fig = px.pie(
            cost_breakdown,
            names="Cost Component",
            values="Amount",
            hole=0.65,
            color_discrete_sequence=[
                NIGHT_COLOR,
                DAY_COLOR,
                NEUTRAL_COLOR
            ],
            title="Operating Cost Composition"
        )

        fig.update_traces(
            textinfo="percent",
            hovertemplate=(
                "%{label}<br>"
                "Cost: ₹%{value:,.2f}<br>"
                "Share: %{percent}"
                "<extra></extra>"
            )
        )

        fig.update_layout(
            template="aurora",
            height=350,
            paper_bgcolor=CARD_COLOR,
            plot_bgcolor=CARD_COLOR,
            legend=dict(
                orientation="h",
                y=-0.1
            ),
            margin=dict(l=20, r=20, t=50, b=40)
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    with col2:

        fig = go.Figure(
            go.Waterfall(
                measure=[
                    "absolute",
                    "relative",
                    "relative",
                    "relative",
                    "total"
                ],
                x=[
                    "Net Revenue",
                    "Rider Cost",
                    "Packaging",
                    "Store Cost",
                    "Final Margin"
                ],
                y=[
                    total_net_revenue,
                    -total_rider_cost,
                    -total_packaging_cost,
                    -total_store_cost,
                    0
                ],
                increasing=dict(
                    marker=dict(color=POSITIVE_COLOR)
                ),
                decreasing=dict(
                    marker=dict(color=NEGATIVE_COLOR)
                ),
                totals=dict(
                    marker=dict(color=NIGHT_COLOR)
                ),
                connector=dict(
                    line=dict(color=BORDER_COLOR)
                ),
                hovertemplate=(
                    "%{x}<br>"
                    "₹%{y:,.2f}"
                    "<extra></extra>"
                )
            )
        )

        fig.update_layout(
            template="aurora",
            title="Contribution Margin Bridge",
            height=350,
            paper_bgcolor=CARD_COLOR,
            plot_bgcolor=CARD_COLOR,
            showlegend=False,
            yaxis=dict(
                tickprefix="₹",
                gridcolor=BORDER_COLOR
            ),
            margin=dict(l=20, r=20, t=50, b=40)
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    st.caption(
        "Contribution margin equals net revenue minus "
        "rider, packaging and fixed store operating costs."
    )

    st.divider()

    # Break-even demand analysis

    st.subheader("Break-Even Demand Intelligence")

    st.caption(
        "Evaluate the additional demand required "
        "to achieve financial sustainability in each city."
    )

    break_even_data = break_even_summary.copy()

    break_even_data = break_even_data.sort_values(
        "required_demand_growth_pct"
    )

    fig = go.Figure()

    fig.add_trace(
        go.Bar(
            x=break_even_data[
                "required_demand_growth_pct"
            ],
            y=break_even_data["city"],
            orientation="h",
            marker_color=[
                POSITIVE_COLOR if value <= 10
                else DAY_COLOR if value <= 30
                else NEGATIVE_COLOR
                for value in break_even_data[
                    "required_demand_growth_pct"
                ]
            ],
            text=[
                f"{value:.2f}%"
                for value in break_even_data[
                    "required_demand_growth_pct"
                ]
            ],
            textposition="outside",
            hovertemplate=(
                "%{y}<br>"
                "Required Demand Growth: %{x:.2f}%"
                "<extra></extra>"
            )
        )
    )

    fig.update_layout(
        template="aurora",
        height=350,
        paper_bgcolor=CARD_COLOR,
        plot_bgcolor=CARD_COLOR,
        xaxis_title="Required Demand Growth (%)",
        yaxis_title=None,
        xaxis=dict(
            ticksuffix="%",
            gridcolor=BORDER_COLOR,
            range=[
                0,
                max(
                    10,
                    break_even_data[
                        "required_demand_growth_pct"
                    ].max() * 1.25
                )
            ]
        ),
        yaxis=dict(
            autorange="reversed",
            showgrid=False
        ),
        margin=dict(l=30, r=40, t=30, b=40)
    )

    fig.update_traces(
        marker_line_width=0,
        cliponaxis=False
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.caption(
        "Demand growth requirements are calculated "
        "using the minimum whole-order break-even target "
        "and assume unchanged unit economics."
    )

    st.divider()

    # Interactive profitability simulator

    st.subheader("What-If Profitability Simulator")

    st.caption(
        "Explore how changes in demand, operating costs "
        "and unit economics could influence profitability."
    )

    st.markdown(
        "##### Configure Business Scenario"
    )

    selected_sim_city = st.selectbox(
        "Select City",
        break_even_data["city"].tolist(),
        key="profitability_sim_city"
    )

    city_baseline = break_even_data.loc[
        break_even_data["city"] == selected_sim_city
    ].iloc[0]

    current_orders = float(
        city_baseline["avg_orders_per_store_night"]
    )

    current_fixed_cost = float(
        city_baseline["fixed_cost_per_store_night"]
    )

    current_unit_margin = float(
        city_baseline[
            "cm_per_order_before_store_cost"
        ]
    )

    total_store_nights = int(
        city_baseline["total_store_nights"]
    )

    current_margin = float(
        city_baseline["total_contribution_margin"]
    )

    col1, col2, col3 = st.columns(3)

    with col1:

        demand_growth = st.slider(
            "Night Demand Growth (%)",
            min_value=0,
            max_value=150,
            value=0,
            step=1,
            key="sim_demand_growth"
        )

    with col2:

        cost_reduction = st.slider(
            "Fixed Cost Reduction (%)",
            min_value=0,
            max_value=50,
            value=0,
            step=1,
            key="sim_cost_reduction"
        )

    with col3:

        margin_improvement = st.slider(
            "Margin Improvement per Order (₹)",
            min_value=0,
            max_value=50,
            value=0,
            step=1,
            key="sim_margin_improvement"
        )

    # Scenario calculations

    projected_orders = (
        current_orders *
        (1 + demand_growth / 100)
    )

    projected_fixed_cost = (
        current_fixed_cost *
        (1 - cost_reduction / 100)
    )

    projected_unit_margin = (
        current_unit_margin +
        margin_improvement
    )

    projected_margin_per_night = (
        projected_orders *
        projected_unit_margin -
        projected_fixed_cost
    )

    projected_total_margin = (
        projected_margin_per_night *
        total_store_nights
    )

    margin_change = (
        projected_total_margin -
        current_margin
    )

    if projected_unit_margin > 0:

        projected_break_even = int(
            np.ceil(
                projected_fixed_cost /
                projected_unit_margin
            )
        )

    else:

        projected_break_even = None

    # Projected financial KPI cards

    st.markdown(
        "##### Projected Financial Performance"
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Projected Orders / Store / Night",
        f"{projected_orders:.2f}",
        delta=f"{projected_orders-current_orders:+.2f}"
    )

    col2.metric(
        "Required Break-Even Orders",
        str(projected_break_even)
        if projected_break_even is not None
        else "Not achievable"
    )

    col3.metric(
        "Projected Fixed Cost / Store / Night",
        format_currency(projected_fixed_cost)
    )

    col4.metric(
        "Projected Contribution / Store / Night",
        format_currency(projected_margin_per_night)
    )

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Current City Contribution",
        format_currency(current_margin)
    )

    col2.metric(
        "Projected City Contribution",
        format_currency(projected_total_margin)
    )

    col3.metric(
        "Financial Improvement",
        format_currency(margin_change)
    )

    # Dynamic financial status

    if projected_total_margin > 0.01:

        st.success(
            f"PROFITABLE SCENARIO | "
            f"{selected_sim_city} generates a projected "
            f"positive contribution of "
            f"{format_currency(projected_total_margin)}."
        )

    elif projected_total_margin < -0.01:

        st.error(
            f"LOSS-MAKING SCENARIO | "
            f"{selected_sim_city} remains below "
            f"financial break-even."
        )

    else:

        st.info(
            f"BREAK-EVEN SCENARIO | "
            f"{selected_sim_city} approximately "
            f"covers its operating costs."
        )

    # Current vs projected profitability

    st.markdown(
        "##### Current vs Simulated Profitability"
    )

    scenario_values = [
        current_margin,
        projected_total_margin
    ]

    fig = go.Figure()

    fig.add_trace(
        go.Bar(
            x=[
                "Current Scenario",
                "Simulated Scenario"
            ],
            y=scenario_values,
            marker_color=[
                POSITIVE_COLOR if value >= 0
                else NEGATIVE_COLOR
                for value in scenario_values
            ],
            text=[
                format_currency(value)
                for value in scenario_values
            ],
            textposition="outside",
            hovertemplate=(
                "%{x}<br>"
                "Contribution: ₹%{y:,.2f}"
                "<extra></extra>"
            )
        )
    )

    fig.add_hline(
        y=0,
        line_dash="dash",
        line_color=TEXT_COLOR
    )

    fig.update_layout(
        template="aurora",
        height=350,
        paper_bgcolor=CARD_COLOR,
        plot_bgcolor=CARD_COLOR,
        yaxis_title="Contribution Margin (INR)",
        xaxis_title=None,
        yaxis=dict(
            tickprefix="₹",
            gridcolor=BORDER_COLOR
        ),
        margin=dict(l=30, r=30, t=40, b=40)
    )

    fig.update_traces(
        marker_line_width=0,
        cliponaxis=False
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    # Scenario summary

    st.markdown(
        "##### Scenario Summary"
    )

    scenario_summary = pd.DataFrame({
        "Metric": [
            "Orders per Store per Night",
            "Fixed Cost per Store per Night (INR)",
            "Margin per Order Before Fixed Costs (INR)",
            "Total City Contribution (INR)"
        ],
        "Current": [
            current_orders,
            current_fixed_cost,
            current_unit_margin,
            current_margin
        ],
        "Simulated": [
            projected_orders,
            projected_fixed_cost,
            projected_unit_margin,
            projected_total_margin
        ]
    })

    scenario_summary["Change"] = (
        scenario_summary["Simulated"] -
        scenario_summary["Current"]
    )

    st.dataframe(
        scenario_summary.round(2),
        hide_index=True,
        use_container_width=True
    )

    scenario_export = scenario_summary.copy()

    scenario_export.insert(
        0,
        "City",
        selected_sim_city
    )

    st.download_button(
        label="Download Profitability Scenario",
        data=scenario_export.to_csv(
            index=False
        ).encode("utf-8"),
        file_name="profitability_scenario.csv",
        mime="text/csv"
    )

    with st.expander("Simulation Methodology & Assumptions"):

        st.markdown(
            """
            **Calculation methodology**

            - Projected orders = Current orders ×
              (1 + Demand growth percentage).
            - Projected fixed cost = Current fixed cost ×
              (1 − Cost reduction percentage).
            - Projected unit margin = Current unit margin
              + Margin improvement per order.
            - Break-even orders = Fixed cost divided by
              unit margin, rounded up.
            - Projected contribution = Projected orders
              × Projected unit margin − Fixed cost.

            **Model assumptions**

            - The number of operating store-nights
              remains unchanged.
            - Demand growth does not introduce
              additional capacity costs.
            - Unit economics remain constant except
              for the specified margin improvement.
            - All scenario changes are hypothetical.
            - Results represent sensitivity analysis,
              not predictive forecasts.
            """
        )

    st.divider()

# Retention & Refunds

elif page == "Retention & Refunds":

    st.header("Retention & Refunds")

    st.caption(
        "Understanding customer retention, refund behaviour "
        "and revenue leakage across delivery periods."
    )

    # Prepare analytical data

    refund_data = refund_summary.copy()

    day_refund = refund_data.loc[
        refund_data["order_period"] == "Day"
    ].iloc[0]

    night_refund = refund_data.loc[
        refund_data["order_period"] == "Night"
    ].iloc[0]

    refund_gap = (
        night_refund["refund_rate_pct"]
        - day_refund["refund_rate_pct"]
    )

    relative_refund_increase = (
        night_refund["refund_rate_pct"]
        / day_refund["refund_rate_pct"] - 1
    ) * 100

    # Prepare cohort retention matrix

    cohort_matrix = retention_summary.copy()

    cohort_matrix = cohort_matrix.set_index(
        "cohort_week"
    )

    cohort_matrix = cohort_matrix.apply(
        pd.to_numeric,
        errors="coerce"
    )

    cohort_matrix = cohort_matrix[
        sorted(cohort_matrix.columns, key=int)
    ]

    week_one_retention = cohort_matrix["1"].mean()

    # Executive KPIs

    kpi1, kpi2, kpi3, kpi4 = st.columns(4)

    kpi1.metric(
        "Average Week 1 Retention",
        f"{week_one_retention:.2f}%"
    )

    kpi2.metric(
        "Night Refund Rate",
        f"{night_refund['refund_rate_pct']:.2f}%",
        f"{refund_gap:+.2f} pp vs day",
        delta_color="inverse"
    )

    kpi3.metric(
        "Night Refund Amount",
        format_currency(
            night_refund["total_refund_amount"]
        )
    )

    kpi4.metric(
        "Night GMV Lost to Refunds",
        f"{night_refund['refund_gmv_pct']:.2f}%"
    )

    st.caption(
        "Average Week 1 retention is the unweighted mean "
        "across cohorts with available Week 1 observations."
    )

    st.divider()

    # Customer cohort retention

    st.subheader("Customer Retention Intelligence")

    st.caption(
        "Track the percentage of night customers returning "
        "in subsequent weeks after their first observed "
        "night purchase."
    )

    retention_view = st.radio(
        "Retention Heatmap View",
        [
            "All Weeks",
            "Exclude Acquisition Week"
        ],
        horizontal=True,
        key="retention_heatmap_view"
    )

    heatmap_data = cohort_matrix.copy()

    if retention_view == "Exclude Acquisition Week":

        heatmap_data = heatmap_data.drop(
            columns=["0"],
            errors="ignore"
        )

    fig = go.Figure(
        go.Heatmap(
            z=heatmap_data.values,
            x=[
                f"Week {week}"
                for week in heatmap_data.columns
            ],
            y=[
                f"Cohort {cohort}"
                for cohort in heatmap_data.index
            ],
            colorscale=[
                [0.0, "#1E293B"],
                [0.25, "#4338CA"],
                [0.50, "#8B5CF6"],
                [0.75, "#22D3EE"],
                [1.0, "#2DD4BF"]
            ],
            zmin=0,
            zmax=(
                100
                if retention_view == "All Weeks"
                else max(
                    40,
                    float(heatmap_data.max().max())
                )
            ),
                        text=[
                [
                    f"{value:.1f}%"
                    if pd.notna(value)
                    else ""
                    for value in row
                ]
                for row in heatmap_data.values
            ],
            texttemplate="%{text}",
            textfont=dict(
                size=12,
                color="#FFFFFF"
            ),
            xgap=3,
            ygap=3,
            hoverongaps=False,
            colorbar=dict(
                title="Retention",
                ticksuffix="%"
            ),
            hovertemplate=(
                "%{y}<br>"
                "%{x}<br>"
                "Retention: %{z:.2f}%"
                "<extra></extra>"
            )
        )
    )

    fig.update_layout(
        template="aurora",
        height=430,
        paper_bgcolor=CARD_COLOR,
        plot_bgcolor=CARD_COLOR,
        xaxis_title="Weeks Since First Night Purchase",
        yaxis_title="Acquisition Cohort",
        yaxis=dict(
            autorange="reversed"
        ),
        margin=dict(
            l=20,
            r=20,
            t=25,
            b=45
        )
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.caption(
        "Week 0 represents the acquisition week and is "
        "100% by definition. Blank cells indicate unavailable "
        "observations, not zero retention. The colour scale "
        "adjusts when Week 0 is excluded."
    )

    st.divider()

    # Weekly retention trend

    st.subheader("Weekly Retention Trend")

    st.caption(
        "Compare average retention across observed cohorts "
        "at each stage of the customer lifecycle."
    )

    retention_trend = pd.DataFrame({
        "week": cohort_matrix.columns.astype(int),
        "average_retention": cohort_matrix.mean().values,
        "observed_cohorts": cohort_matrix.count().values
    })

    retention_trend = retention_trend.loc[
        retention_trend["observed_cohorts"] > 0
    ]

    fig = go.Figure()

    fig.add_trace(
        go.Scatter(
            x=retention_trend["week"],
            y=retention_trend["average_retention"],
            mode="lines+markers+text",
            line=dict(
                color=NIGHT_COLOR,
                width=3
            ),
            marker=dict(
                size=9
            ),
            text=[
                f"{value:.1f}%"
                for value in retention_trend[
                    "average_retention"
                ]
            ],
            textposition="top center",
            customdata=retention_trend[
                "observed_cohorts"
            ],
            hovertemplate=(
                "Week %{x}<br>"
                "Average retention: %{y:.2f}%<br>"
                "Observed cohorts: %{customdata}"
                "<extra></extra>"
            )
        )
    )

    fig.update_layout(
        template="aurora",
        height=340,
        paper_bgcolor=CARD_COLOR,
        plot_bgcolor=CARD_COLOR,
        xaxis_title="Weeks Since Acquisition",
        yaxis_title="Average Retention",
        xaxis=dict(
            dtick=1
        ),
        yaxis=dict(
            range=[0, 115],
            ticksuffix="%"
        ),
        margin=dict(
            l=20,
            r=20,
            t=25,
            b=40
        )
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.info(
        f"Retention Insight: Average Week 1 retention "
        f"is {week_one_retention:.2f}%. "
        "Targeted post-purchase engagement may help "
        "encourage customers to return."
    )

    st.caption(
        "Retention averages are unweighted. Later weeks "
        "contain fewer observed cohorts, so changes in "
        "the trend may partly reflect cohort composition."
    )

    st.divider()

    # Refund behaviour

    st.subheader("Refund Behaviour Intelligence")

    st.caption(
        "Evaluate refund frequency and financial impact "
        "across day and night delivery."
    )

    chart1, chart2 = st.columns(2)

    with chart1:

        fig = px.bar(
            refund_data,
            x="order_period",
            y="refund_rate_pct",
            color="order_period",
            color_discrete_map={
                "Day": DAY_COLOR,
                "Night": NIGHT_COLOR
            },
            text="refund_rate_pct",
            title="Refund Rate Comparison",
            labels={
                "order_period": "Order Period",
                "refund_rate_pct": "Refund Rate (%)"
            }
        )

        fig.update_traces(
            texttemplate="%{text:.2f}%",
            textposition="outside",
            cliponaxis=False
        )

        fig.update_layout(
            template="aurora",
            height=330,
            showlegend=False,
            paper_bgcolor=CARD_COLOR,
            plot_bgcolor=CARD_COLOR,
            yaxis=dict(
                ticksuffix="%",
                range=[
                    0,
                    refund_data["refund_rate_pct"].max()
                    * 1.25
                ]
            )
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    with chart2:

        fig = px.bar(
            refund_data,
            x="order_period",
            y="refund_gmv_pct",
            color="order_period",
            color_discrete_map={
                "Day": DAY_COLOR,
                "Night": NIGHT_COLOR
            },
            text="refund_gmv_pct",
            title="GMV Lost to Refunds",
            labels={
                "order_period": "Order Period",
                "refund_gmv_pct": "GMV Lost (%)"
            }
        )

        fig.update_traces(
            texttemplate="%{text:.2f}%",
            textposition="outside",
            cliponaxis=False
        )

        fig.update_layout(
            template="aurora",
            height=330,
            showlegend=False,
            paper_bgcolor=CARD_COLOR,
            plot_bgcolor=CARD_COLOR,
            yaxis=dict(
                ticksuffix="%",
                range=[
                    0,
                    refund_data["refund_gmv_pct"].max()
                    * 1.25
                ]
            )
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    st.warning(
        f"Night orders have a refund rate "
        f"{relative_refund_increase:.2f}% higher "
        "than day orders. Refund prevention should "
        "be a priority when improving night delivery "
        "unit economics."
    )

    st.divider()

    # Revenue leakage

    st.subheader("Revenue Leakage Analysis")

    st.caption(
        "Quantify the financial impact of refunds "
        "on gross merchandise value."
    )

    leak1, leak2, leak3 = st.columns(3)

    leak1.metric(
        "Night Gross GMV",
        format_currency(
            night_refund["gross_gmv"]
        )
    )

    leak2.metric(
        "Night Refund Leakage",
        format_currency(
            night_refund["total_refund_amount"]
        )
    )

    leak3.metric(
        "Night Net GMV",
        format_currency(
            night_refund["net_gmv"]
        )
    )

    fig = go.Figure(
        go.Waterfall(
            orientation="v",
            measure=[
                "absolute",
                "relative",
                "total"
            ],
            x=[
                "Gross GMV",
                "Refund Leakage",
                "Net GMV"
            ],
            y=[
                night_refund["gross_gmv"],
                -night_refund["total_refund_amount"],
                0
            ],
            text=[
                format_currency(
                    night_refund["gross_gmv"]
                ),
                format_currency(
                    -night_refund["total_refund_amount"]
                ),
                format_currency(
                    night_refund["net_gmv"]
                )
            ],
            textposition="outside",
            decreasing=dict(
                marker=dict(
                    color=NEGATIVE_COLOR
                )
            ),
            increasing=dict(
                marker=dict(
                    color=DAY_COLOR
                )
            ),
            totals=dict(
                marker=dict(
                    color=NIGHT_COLOR
                )
            ),
            connector=dict(
                line=dict(
                    color=BORDER_COLOR
                )
            )
        )
    )

    fig.update_layout(
        template="aurora",
        height=360,
        paper_bgcolor=CARD_COLOR,
        plot_bgcolor=CARD_COLOR,
        yaxis_title="GMV (INR)",
        showlegend=False,
        margin=dict(
            l=20,
            r=20,
            t=40,
            b=40
        )
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.caption(
        "Net GMV equals gross GMV minus refund amounts. "
        "GMV is transaction value, not company profit."
    )

    st.divider()

    # Refund reduction opportunity

    st.subheader("Refund Reduction Opportunity")

    st.caption(
        "Estimate potential GMV recovery if night refund "
        "frequency is reduced."
    )

    target_refund_rate = st.slider(
        "Target Night Refund Rate (%)",
        min_value=0.0,
        max_value=round(
            float(night_refund["refund_rate_pct"]),
            4
        ),
        value=round(
            float(day_refund["refund_rate_pct"]),
            2
        ),
        step=0.01,
        format="%.2f%%"
    )

    projected_refunded_orders = (
        night_refund["total_orders"]
        * target_refund_rate / 100
    )

    projected_refund_amount = (
        projected_refunded_orders
        * night_refund[
            "avg_refund_per_refunded_order"
        ]
    )

    potential_recovery = max(
        0,
        night_refund["total_refund_amount"]
        - projected_refund_amount
    )

    opportunity1, opportunity2, opportunity3 = (
        st.columns(3)
    )

    opportunity1.metric(
        "Projected Refunded Orders",
        f"{projected_refunded_orders:,.0f}"
    )

    opportunity2.metric(
        "Projected Refund Amount",
        format_currency(
            projected_refund_amount
        )
    )

    opportunity3.metric(
        "Potential GMV Recovery",
        format_currency(
            potential_recovery
        )
    )

    st.caption(
        "Scenario assumes unchanged order volume and "
        "average refund amount. Estimated GMV recovery "
        "is not equivalent to incremental profit."
    )

    st.divider()

    # Refund summary table

    st.subheader("Refund Performance Summary")

    refund_display = refund_data[
        [
            "order_period",
            "total_orders",
            "refunded_orders",
            "refund_rate_pct",
            "total_refund_amount",
            "refund_gmv_pct",
            "avg_refund_per_refunded_order"
        ]
    ].rename(
        columns={
            "order_period": "Order Period",
            "total_orders": "Total Orders",
            "refunded_orders": "Refunded Orders",
            "refund_rate_pct": "Refund Rate",
            "total_refund_amount": "Refund Amount",
            "refund_gmv_pct": "GMV Lost",
            "avg_refund_per_refunded_order":
                "Average Refund"
        }
    )

    st.dataframe(
        refund_display,
        use_container_width=True,
        hide_index=True,
        column_config={
            "Refund Rate": st.column_config.NumberColumn(
                format="%.2f%%"
            ),
            "Refund Amount": st.column_config.NumberColumn(
                format="₹%.2f"
            ),
            "GMV Lost": st.column_config.NumberColumn(
                format="%.2f%%"
            ),
            "Average Refund": st.column_config.NumberColumn(
                format="₹%.2f"
            )
        }
    )

    download1, download2 = st.columns(2)

    with download1:

        st.download_button(
            label="Download Refund Performance",
            data=refund_data.to_csv(
                index=False
            ).encode("utf-8"),
            file_name="refund_performance.csv",
            mime="text/csv"
        )

    with download2:

        st.download_button(
            label="Download Cohort Retention",
            data=retention_summary.to_csv(
                index=False
            ).encode("utf-8"),
            file_name="cohort_retention.csv",
            mime="text/csv"
        )

    st.divider()

    # Strategic recommendations

    st.subheader("Strategic Retention Insights")

    insight1, insight2 = st.columns(2)

    with insight1:

        st.markdown("### Customer Retention")

        st.markdown(
            """
            - Encourage second purchases through targeted
              post-purchase engagement.
            - Monitor weekly customer retention by cohort.
            - Evaluate retention campaigns against
              incremental contribution margin.
            """
        )

    with insight2:

        st.markdown("### Refund Prevention")

        st.markdown(
            """
            - Investigate the root causes of night refunds.
            - Review fulfilment accuracy and product quality.
            - Monitor refund frequency and financial
              impact at the store level.
            """
        )

    st.info(
        "Strategic recommendation: Prioritise refund "
        "prevention and sustainable customer retention "
        "before increasing promotional expenditure "
        "or expanding night delivery operations."
    )


# ============================================================
# FREE-DELIVERY EXPERIMENT
# ============================================================

elif page == "Free-Delivery Experiment":

    st.header("Free-Delivery Experiment")

    st.caption(
        "Evaluating the statistical effectiveness and "
        "commercial viability of free night delivery."
    )

    control = experiment_summary.loc[
        experiment_summary["experiment_group"] == "control"
    ].iloc[0]

    treatment = experiment_summary.loc[
        experiment_summary["experiment_group"] == "free_delivery"
    ].iloc[0]

    test_result = experiment_test_summary.iloc[0]

    # Load extended experiment analysis

    weekly_experiment_summary = load_summary(
        "experiment_weekly_performance.csv"
    )

    weekly_treatment_effect = load_summary(
        "experiment_weekly_treatment_effect.csv"
    )

    novelty_summary = load_summary(
        "experiment_novelty_summary.csv"
    )

    novelty_test_summary = load_summary(
        "experiment_novelty_statistical_test.csv"
    )

    novelty_result = novelty_test_summary.iloc[0]

        # Load extended experiment validation results

    allocation_summary = load_summary(
        "experiment_allocation_check.csv"
    )

    assignment_timing_summary = load_summary(
        "experiment_assignment_timing.csv"
    )

    baseline_summary = load_summary(
        "experiment_baseline_summary.csv"
    )

    baseline_balance_tests = load_summary(
        "experiment_baseline_balance_tests.csv"
    )

    extended_experiment_summary = load_summary(
        "experiment_extended_performance.csv"
    )

    conversion_test_summary = load_summary(
        "experiment_conversion_statistical_test.csv"
    )

    aov_test_summary = load_summary(
        "experiment_aov_statistical_test.csv"
    )

    experiment_financial_summary = load_summary(
        "experiment_financial_summary.csv"
    )

    customer_margin_summary = load_summary(
        "experiment_customer_margin_summary.csv"
    )

    margin_test_summary = load_summary(
        "experiment_margin_statistical_test.csv"
    )

    order_lift = test_result["percentage_lift"]

    absolute_lift = test_result["absolute_lift"]

    p_value = test_result["p_value"]

    total_participants = int(
        control["assigned_customers"]
        + treatment["assigned_customers"]
    )

    purchase_rate_lift = (
        treatment["night_purchase_rate_pct"]
        - control["night_purchase_rate_pct"]
    )

    gmv_lift = (
        treatment["night_gmv_per_user"]
        / control["night_gmv_per_user"] - 1
    ) * 100

    # Executive experiment KPIs

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Experiment Participants",
        f"{total_participants:,}"
    )

    col2.metric(
        "Night Order Lift",
        f"+{order_lift:.2f}%"
    )

    col3.metric(
        "GMV per User Lift",
        f"+{gmv_lift:.2f}%"
    )

    col4.metric(
        "Statistical P-Value",
        f"{p_value:.2e}"
    )

    if p_value < 0.05:

        st.success(
            "STATISTICALLY SIGNIFICANT RESULT | "
            "Free delivery increases night orders per "
            "assigned customer at the 5% significance level."
        )

    else:

        st.warning(
            "The experiment does not establish a statistically "
            "significant difference at the 5% significance level."
        )

    st.divider()

    # Experiment design

    st.subheader("Experiment Design")

    st.caption(
        "Compare customers assigned to standard night "
        "delivery pricing and free night delivery."
    )

    left, right = st.columns(2)

    with left:

        st.markdown("### Control Group")

        st.metric(
            "Assigned Customers",
            f"{int(control['assigned_customers']):,}"
        )

        st.markdown(
            """
            - Standard night delivery pricing.
            - Baseline customer purchasing behaviour.
            - Reference group for measuring treatment impact.
            """
        )

        st.metric(
            "Delivery Fees Collected",
            format_currency(control["total_delivery_fee"])
        )

    with right:

        st.markdown("### Treatment Group")

        st.metric(
            "Assigned Customers",
            f"{int(treatment['assigned_customers']):,}"
        )

        st.markdown(
            """
            - Free night delivery.
            - Reduced customer delivery charges.
            - Measures purchasing response to the incentive.
            """
        )

        st.metric(
            "Delivery Fees Collected",
            format_currency(treatment["total_delivery_fee"])
        )

    st.caption(
        "Experiment metrics are calculated per assigned "
        "customer, including customers who placed no "
        "night orders."
    )

    st.divider()

    # Experiment performance

    # -------------------------------------------------
    # Experiment Validity and Baseline Balance
    # -------------------------------------------------

    st.divider()

    st.subheader("Experiment Validity & Baseline Balance")

    st.caption(
        "Evaluating sample allocation, assignment timing "
        "and pre-experiment customer comparability."
    )

    # Sample ratio mismatch validation

    observed = allocation_summary[
        "assigned_customers"
    ].to_numpy()

    expected = allocation_summary[
        "expected_customers"
    ].to_numpy()

    from scipy.stats import chisquare

    allocation_stat, allocation_p = chisquare(
        f_obs=observed,
        f_exp=expected
    )

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Control Allocation",
        f"{observed[0] / observed.sum():.2%}"
    )

    col2.metric(
        "Treatment Allocation",
        f"{observed[1] / observed.sum():.2%}"
    )

    col3.metric(
        "Allocation Test P-Value",
        f"{allocation_p:.4f}"
    )

    if allocation_p >= 0.05:

        st.success(
            "No statistically significant sample ratio "
            "mismatch detected against the expected "
            "50:50 allocation."
        )

    else:

        st.warning(
            "Significant sample ratio mismatch detected."
        )

    st.caption(
        "Balanced allocation supports the experimental "
        "design but does not independently prove "
        "successful randomisation."
    )

    # Assignment timing

    st.markdown("#### Assignment Timing Validation")

    st.dataframe(
        assignment_timing_summary,
        use_container_width=True,
        hide_index=True
    )

    # Baseline customer behaviour

    st.markdown("#### Pre-Experiment Baseline Balance")

    fig_baseline = px.bar(
        baseline_balance_tests,
        x="metric",
        y="standardised_mean_difference",
        color_discrete_sequence=["#22D3EE"],
        text_auto=".4f",
        labels={
            "metric": "Baseline Metric",
            "standardised_mean_difference":
                "Standardised Mean Difference"
        },
        title="Pre-Experiment Standardised Mean Differences"
    )

    fig_baseline.add_hline(
        y=0.1,
        line_dash="dash",
        line_color="#F59E0B",
        annotation_text="+0.10 threshold"
    )

    fig_baseline.add_hline(
        y=-0.1,
        line_dash="dash",
        line_color="#F59E0B",
        annotation_text="-0.10 threshold"
    )
    fig_baseline.update_xaxes(
        tickmode="array",
        tickvals=[
            "baseline_orders",
            "baseline_gmv",
            "baseline_purchase_rate"
        ],
        ticktext=[
            "Order Frequency",
            "Gross Merchandise Value",
            "Purchase Rate"
        ]
    )

    fig_baseline.update_traces(
        textposition="outside",
        textfont_color="#E2E8F0"
    )

    fig_baseline.update_yaxes(
        range=[-0.13, 0.13]
    )

    fig_baseline.update_layout(
        height=400,
        showlegend=False
    )

    st.plotly_chart(
        fig_baseline,
        use_container_width=True
    )

    st.info(
        "All observed baseline standardised mean "
        "differences are below 0.10 in absolute magnitude, "
        "indicating small measured baseline differences. "
        "However, baseline purchase rate differs "
        "statistically between the groups."
    )

    with st.expander("View Baseline Statistical Evidence"):

        st.dataframe(
            baseline_summary.round(4),
            use_container_width=True,
            hide_index=True
        )

        st.dataframe(
            baseline_balance_tests.round(4),
            use_container_width=True,
            hide_index=True
        )

        st.download_button(
            label="Download Baseline Balance Analysis",
            data=baseline_balance_tests.to_csv(index=False),
            file_name="experiment_baseline_balance_tests.csv",
            mime="text/csv"
        )

    st.divider()

    st.subheader("Experiment Performance Intelligence")

    st.caption(
        "Compare purchasing activity and customer spending "
        "across the two experiment groups."
    )

    comparison_metrics = [
        (
            "Night Orders per Assigned User",
            "night_orders_per_user",
            ".4f",
            ""
        ),
        (
            "Night Purchase Rate",
            "night_purchase_rate_pct",
            ".2f",
            "%"
        ),
        (
            "Gross GMV per Assigned User",
            "night_gmv_per_user",
            ".2f",
            ""
        )
    ]

    chart_columns = st.columns(3)

    for i, (
        chart_title,
        column_name,
        number_format,
        suffix
    ) in enumerate(comparison_metrics):

        values = [
            float(control[column_name]),
            float(treatment[column_name])
        ]

        prefix = (
            "₹" if column_name == "night_gmv_per_user"
            else ""
        )

        fig = go.Figure()

        fig.add_trace(
            go.Bar(
                x=["Control", "Free Delivery"],
                y=values,
                marker_color=[
                    DAY_COLOR,
                    NIGHT_COLOR
                ],
                marker_line_width=0,
                text=[
                    f"{prefix}{value:{number_format}}{suffix}"
                    for value in values
                ],
                textposition="outside",
                cliponaxis=False
            )
        )

        fig.update_layout(
            template="aurora",
            title=dict(
                text=chart_title,
                x=0.5,
                font=dict(size=15)
            ),
            height=320,
            paper_bgcolor=CARD_COLOR,
            plot_bgcolor=CARD_COLOR,
            showlegend=False,
            bargap=0.40,
            margin=dict(
                l=20,
                r=20,
                t=60,
                b=40
            ),
            yaxis=dict(
                range=[0, max(values) * 1.25],
                ticksuffix=suffix,
                tickprefix=prefix,
                gridcolor=BORDER_COLOR
            ),
            xaxis=dict(
                showgrid=False
            )
        )

        with chart_columns[i]:

            st.plotly_chart(
                fig,
                use_container_width=True,
                theme=None,
                config={"displayModeBar": False}
            )

    st.info(
        f"Free delivery increases night orders per assigned "
        f"customer by {order_lift:.2f}% and gross GMV per "
        f"assigned customer by {gmv_lift:.2f}%. "
        f"The night purchase rate increases by "
        f"{purchase_rate_lift:.2f} percentage points."
    )

    st.divider()

    # ========================================================
    # STATISTICAL SIGNIFICANCE ANALYSIS
    # ========================================================

    st.subheader("Statistical Significance Analysis")

    st.caption(
        "Evaluate whether the observed improvement in night "
        "ordering behaviour is statistically significant."
    )

    with st.expander("Statistical Hypotheses", expanded=True):

        st.markdown(
            """
            **Null Hypothesis (H₀)**

            There is no difference in average night orders
            per assigned customer between the control
            and treatment groups.

            **Alternative Hypothesis (H₁)**

            There is a difference in average night orders
            per assigned customer between the two groups.

            **Primary Metric**

            Night orders per assigned customer.
            """
        )

    significance_level = st.select_slider(
        "Select Significance Level",
        options=[0.01, 0.05, 0.10],
        value=0.05,
        format_func=lambda x: f"{x:.0%}",
        key="experiment_significance"
    )

    ci_lower = float(test_result["ci_lower_95"])
    ci_upper = float(test_result["ci_upper_95"])
    t_statistic = float(test_result["t_statistic"])

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Absolute Order Lift",
        f"+{absolute_lift:.4f}"
    )

    col2.metric(
        "T-Statistic",
        f"{t_statistic:.4f}"
    )

    col3.metric(
        "P-Value",
        f"{p_value:.2e}"
    )

    col4.metric(
        "Significance Level",
        f"{significance_level:.0%}"
    )

    if p_value < significance_level:

        st.success(
            "REJECT NULL HYPOTHESIS | "
            "The observed difference is statistically "
            "significant at the selected significance level."
        )

    else:

        st.warning(
            "FAIL TO REJECT NULL HYPOTHESIS | "
            "There is insufficient statistical evidence "
            "at the selected significance level."
        )

    # Confidence interval visualisation

    st.subheader("Confidence Interval Intelligence")

    st.caption(
        "Visualise the estimated treatment effect and "
        "its associated statistical uncertainty."
    )

    fig = go.Figure()

    fig.add_trace(
        go.Scatter(
            x=[absolute_lift],
            y=["Treatment Effect"],
            mode="markers",
            marker=dict(
                color=NIGHT_COLOR,
                size=18
            ),
            error_x=dict(
                type="data",
                symmetric=False,
                array=[ci_upper - absolute_lift],
                arrayminus=[absolute_lift - ci_lower],
                color=NIGHT_COLOR,
                thickness=4,
                width=12
            ),
            hovertemplate=(
                "Estimated lift: %{x:.4f}"
                "<extra></extra>"
            ),
            name="Estimated Treatment Effect"
        )
    )

    fig.add_vline(
        x=0,
        line_dash="dash",
        line_color=NEGATIVE_COLOR,
        annotation_text="No Effect",
        annotation_position="top right"
    )

    fig.update_layout(
        template="aurora",
        height=260,
        paper_bgcolor=CARD_COLOR,
        plot_bgcolor=CARD_COLOR,
        showlegend=False,
        xaxis_title="Additional Night Orders per Assigned User",
        yaxis_title=None,
        xaxis=dict(
            range=[
                min(-0.03, ci_lower - 0.03),
                ci_upper + 0.04
            ],
            gridcolor=BORDER_COLOR
        ),
        yaxis=dict(
            showgrid=False
        ),
        margin=dict(
            l=20,
            r=30,
            t=45,
            b=45
        )
    )

    st.plotly_chart(
        fig,
        use_container_width=True,
        theme=None,
        config={"displayModeBar": False}
    )

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Lower Confidence Bound",
        f"{ci_lower:.4f}"
    )

    col2.metric(
        "Estimated Treatment Effect",
        f"{absolute_lift:.4f}"
    )

    col3.metric(
        "Upper Confidence Bound",
        f"{ci_upper:.4f}"
    )

    st.info(
        f"The estimated treatment effect is "
        f"{absolute_lift:.4f} additional night orders "
        f"per assigned customer, with a 95% confidence "
        f"interval of {ci_lower:.4f} to {ci_upper:.4f}."
    )

    st.caption(
        "The confidence interval remains fixed at 95%. "
        "The significance-level selector changes only "
        "the hypothesis-testing decision."
    )

    st.divider()

    # ========================================================
    # COMMERCIAL VIABILITY ANALYSIS
    # ========================================================

    # Customer Behaviour Treatment Effects

    st.divider()

    st.subheader("Customer Behaviour Treatment Effects")

    conversion_result = conversion_test_summary.iloc[0]
    aov_result = aov_test_summary.iloc[0]

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Night Order Frequency Lift",
        f"{order_lift:+.2f}%"
    )

    col2.metric(
        "Purchase Conversion Lift",
        f'{conversion_result["relative_lift_pct"]:+.2f}%'
    )

    col3.metric(
        "Average Order Value Lift",
        f'{aov_result["relative_lift_pct"]:+.2f}%'
    )

    treatment_comparison = pd.DataFrame({
        "Metric": [
            "Night Order Frequency",
            "Purchase Conversion",
            "Average Order Value"
        ],
        "Relative Lift (%)": [
            order_lift,
            conversion_result["relative_lift_pct"],
            aov_result["relative_lift_pct"]
        ],
        "P-Value": [
            p_value,
            conversion_result["p_value"],
            aov_result["p_value"]
        ]
    })

    treatment_comparison["Significance"] = np.where(
        treatment_comparison["P-Value"] < 0.05,
        "Significant",
        "Not Significant"
    )

    fig_behaviour_effect = px.bar(
        treatment_comparison,
        x="Relative Lift (%)",
        y="Metric",
        orientation="h",
        color="Significance",
        color_discrete_map={
            "Significant": "#22D3EE",
            "Not Significant": "#94A3B8"
        },
        text_auto=".2f",
        title="Customer Behaviour Treatment Effects",
        hover_data=["P-Value"]
    )

    fig_behaviour_effect.update_traces(
        textposition="outside",
        texttemplate="%{x:.2f}%"
    )

    fig_behaviour_effect.update_layout(
        height=350,
        xaxis_range=[0, 18],
        legend_title_text=""
    )

    fig_behaviour_effect.update_yaxes(
        autorange="reversed"
    )

    st.plotly_chart(
        fig_behaviour_effect,
        use_container_width=True
    )

    st.info(
        "Free delivery significantly increased night order "
        "frequency, but neither customer conversion nor "
        "average order value improved significantly."
    )

    with st.expander("View Customer Behaviour Statistical Evidence"):

        st.markdown("**Purchase Conversion Test**")

        st.dataframe(
            conversion_test_summary,
            use_container_width=True,
            hide_index=True
        )

        st.markdown("**Average Order Value Test**")

        st.dataframe(
            aov_test_summary,
            use_container_width=True,
            hide_index=True
        )

        st.markdown("**Extended Experiment Performance**")

        st.dataframe(
            extended_experiment_summary.round(4),
            use_container_width=True,
            hide_index=True
        )

    # Actual Financial Treatment Impact

    st.divider()

    st.subheader("Actual Financial Treatment Impact")

    margin_result = margin_test_summary.iloc[0]

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Control Margin / User",
        f'₹{margin_result["control_mean"]:.2f}'
    )

    col2.metric(
        "Free Delivery Margin / User",
        f'₹{margin_result["treatment_mean"]:.2f}'
    )

    col3.metric(
        "Financial Treatment Effect",
        f'₹{margin_result["absolute_difference"]:+.2f}',
        delta=f'{margin_result["percentage_change"]:.2f}%'
    )

    col4.metric(
        "Financial Test P-Value",
        f'{margin_result["p_value"]:.2e}'
    )

    financial_comparison = pd.DataFrame({
        "Experiment Group": [
            "Control",
            "Free Delivery"
        ],
        "Contribution Margin per User": [
            margin_result["control_mean"],
            margin_result["treatment_mean"]
        ]
    })

    fig_actual_financial = px.bar(
        financial_comparison,
        x="Experiment Group",
        y="Contribution Margin per User",
        color="Experiment Group",
        color_discrete_map={
            "Control": "#22D3EE",
            "Free Delivery": "#A78BFA"
        },
        text_auto=".2f",
        title="Observed Contribution Margin per Assigned User"
    )

    fig_actual_financial.update_traces(
        textposition="outside",
        texttemplate="₹%{y:.2f}"
    )

    fig_actual_financial.update_layout(
        height=380,
        showlegend=False
    )

    fig_actual_financial.update_yaxes(
        range=[
            0,
            financial_comparison[
                "Contribution Margin per User"
            ].max() * 1.2
        ]
    )

    st.plotly_chart(
        fig_actual_financial,
        use_container_width=True
    )

    st.error(
        "Free delivery increased night order frequency "
        "but significantly reduced contribution margin "
        "per assigned customer."
    )

    st.markdown(
        f"""
        **95% Confidence Interval:**
        ₹{margin_result["ci_lower_95"]:.2f} to
        ₹{margin_result["ci_upper_95"]:.2f}
        per assigned customer.
        """
    )

    st.caption(
        "Shared fixed store costs are excluded. "
        "Financial estimates follow the supplied "
        "cost-sheet revenue definition."
    )

    with st.expander("View Financial Statistical Evidence"):

        st.dataframe(
            experiment_financial_summary.round(4),
            use_container_width=True,
            hide_index=True
        )

        st.dataframe(
            customer_margin_summary.round(4),
            use_container_width=True,
            hide_index=True
        )

        st.dataframe(
            margin_test_summary,
            use_container_width=True,
            hide_index=True
        )

        st.download_button(
            label="Download Financial Statistical Analysis",
            data=margin_test_summary.to_csv(index=False),
            file_name="experiment_margin_statistical_test.csv",
            mime="text/csv"
        )

    st.divider()

    st.subheader("Commercial Viability Intelligence")

    st.caption(
        "Assess whether incremental demand can compensate "
        "for the delivery fee revenue sacrificed."
    )

    treatment_users = float(
        treatment["assigned_customers"]
    )

    expected_baseline_orders = (
        control["night_orders_per_user"]
        * treatment_users
    )

    actual_treatment_orders = float(
        treatment["total_night_orders"]
    )

    incremental_orders = (
        actual_treatment_orders
        - expected_baseline_orders
    )

    baseline_fee_per_order = (
        control["total_delivery_fee"]
        / control["total_night_orders"]
    )

    expected_baseline_fees = (
        expected_baseline_orders
        * baseline_fee_per_order
    )

    estimated_fee_loss = (
        expected_baseline_fees
        - treatment["total_delivery_fee"]
    )

    required_incremental_margin = (
        estimated_fee_loss / incremental_orders
        if incremental_orders > 0
        else np.nan
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Expected Baseline Orders",
        f"{expected_baseline_orders:,.0f}"
    )

    col2.metric(
        "Incremental Night Orders",
        f"{incremental_orders:,.0f}"
    )

    col3.metric(
        "Estimated Fee Revenue Lost",
        format_currency(estimated_fee_loss)
    )

    col4.metric(
        "Required Margin / Extra Order",
        format_currency(required_incremental_margin)
    )

    fig = go.Figure()

    fig.add_trace(
        go.Bar(
            x=[
                "Expected Baseline Orders",
                "Actual Treatment Orders"
            ],
            y=[
                expected_baseline_orders,
                actual_treatment_orders
            ],
            marker_color=[
                NEUTRAL_COLOR,
                NIGHT_COLOR
            ],
            marker_line_width=0,
            text=[
                f"{expected_baseline_orders:,.0f}",
                f"{actual_treatment_orders:,.0f}"
            ],
            textposition="outside",
            cliponaxis=False
        )
    )

    fig.update_layout(
        template="aurora",
        height=340,
        paper_bgcolor=CARD_COLOR,
        plot_bgcolor=CARD_COLOR,
        showlegend=False,
        yaxis_title="Night Orders",
        bargap=0.45,
        yaxis=dict(
            range=[
                0,
                actual_treatment_orders * 1.25
            ],
            gridcolor=BORDER_COLOR
        ),
        margin=dict(
            l=20,
            r=20,
            t=35,
            b=40
        )
    )

    st.plotly_chart(
        fig,
        use_container_width=True,
        theme=None,
        config={"displayModeBar": False}
    )

    st.warning(
        "Statistical significance does not guarantee "
        "commercial profitability. Incremental orders "
        "must generate sufficient contribution to offset "
        "the estimated delivery fee revenue lost."
    )

    # ========================================================
    # EXPERIMENT ECONOMICS SIMULATOR
    # ========================================================

    st.subheader("Experiment Economics Simulator")

    st.caption(
        "Estimate the incremental financial impact "
        "under different contribution margin assumptions."
    )

    assumed_margin = st.slider(
        "Assumed Contribution per Additional Order (₹)",
        min_value=0,
        max_value=250,
        value=50,
        step=5,
        key="experiment_margin_simulator"
    )

    incremental_contribution = (
        incremental_orders * assumed_margin
    )

    estimated_financial_impact = (
        incremental_contribution
        - estimated_fee_loss
    )

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Incremental Contribution",
        format_currency(incremental_contribution)
    )

    col2.metric(
        "Estimated Fee Revenue Lost",
        format_currency(estimated_fee_loss)
    )

    col3.metric(
        "Estimated Financial Impact",
        format_currency(estimated_financial_impact)
    )

    fig = go.Figure()

    fig.add_trace(
        go.Bar(
            x=[
                "Incremental Contribution",
                "Fee Revenue Lost",
                "Net Financial Impact"
            ],
            y=[
                incremental_contribution,
                -estimated_fee_loss,
                estimated_financial_impact
            ],
            marker_color=[
                POSITIVE_COLOR,
                NEGATIVE_COLOR,
                POSITIVE_COLOR
                if estimated_financial_impact >= 0
                else NEGATIVE_COLOR
            ],
            marker_line_width=0,
            text=[
                format_currency(incremental_contribution),
                format_currency(-estimated_fee_loss),
                format_currency(estimated_financial_impact)
            ],
            textposition="outside",
            cliponaxis=False
        )
    )

    fig.add_hline(
        y=0,
        line_dash="dash",
        line_color=NEUTRAL_COLOR
    )

    fig.update_layout(
        template="aurora",
        height=360,
        paper_bgcolor=CARD_COLOR,
        plot_bgcolor=CARD_COLOR,
        showlegend=False,
        yaxis_title="Estimated Financial Impact (INR)",
        margin=dict(
            l=20,
            r=20,
            t=40,
            b=40
        )
    )

    st.plotly_chart(
        fig,
        use_container_width=True,
        theme=None,
        config={"displayModeBar": False}
    )

    if estimated_financial_impact >= 0:

        st.success(
            "POSITIVE SCENARIO | Incremental contribution "
            "covers the estimated delivery fee revenue lost."
        )

    else:

        st.error(
            "NEGATIVE SCENARIO | Incremental contribution "
            "does not cover the estimated delivery fee "
            "revenue lost."
        )

    with st.expander("Commercial Analysis Methodology"):

        st.markdown(
            """
            **Calculation methodology**

            - Expected baseline orders = Control orders
              per user × Treatment customers.
            - Incremental orders = Actual treatment orders
              minus expected baseline orders.
            - Estimated fee revenue lost = Expected
              baseline delivery fees minus actual
              treatment delivery fees.
            - Required margin = Estimated fee revenue
              lost divided by incremental orders.
            - Estimated financial impact = Incremental
              orders × Assumed contribution per order
              minus estimated fee revenue lost.

            **Model assumptions**

            - Control behaviour represents the expected
              treatment behaviour without free delivery.
            - Contribution per additional order excludes
              delivery fee revenue and includes variable costs.
            - Fixed operating costs remain unchanged.
            - Changes in basket composition and customer
              behaviour are not separately modelled.
            - This is a simplified scenario analysis,
              not a measurement of actual experiment profit.
            """
        )

    st.divider()

    # ========================================================
    # EXPERIMENT PERFORMANCE SUMMARY
    # ========================================================

    st.subheader("Experiment Performance Summary")

    experiment_display = experiment_summary[
        [
            "experiment_group",
            "assigned_customers",
            "night_purchasers",
            "total_night_orders",
            "night_orders_per_user",
            "night_purchase_rate_pct",
            "night_gmv_per_user",
            "total_delivery_fee"
        ]
    ].copy()

    experiment_display["experiment_group"] = (
        experiment_display["experiment_group"].map(
            {
                "control": "Control",
                "free_delivery": "Free Delivery"
            }
        )
    )

    experiment_display.columns = [
        "Experiment Group",
        "Assigned Customers",
        "Night Purchasers",
        "Night Orders",
        "Orders per User",
        "Purchase Rate (%)",
        "GMV per User (INR)",
        "Delivery Fees (INR)"
    ]

    st.dataframe(
        experiment_display.round(4),
        use_container_width=True,
        hide_index=True
    )

    col1, col2 = st.columns(2)

    with col1:

        st.download_button(
            label="Download Experiment Performance",
            data=experiment_display.to_csv(
                index=False
            ).encode("utf-8"),
            file_name="experiment_performance.csv",
            mime="text/csv"
        )

    with col2:

        st.download_button(
            label="Download Statistical Test Results",
            data=experiment_test_summary.to_csv(
                index=False
            ).encode("utf-8"),
            file_name="experiment_statistical_test.csv",
            mime="text/csv"
        )

    st.divider()

    # Strategic recommendations

    st.subheader("Strategic Experiment Insights")

    left, right = st.columns(2)

    with left:

        st.markdown("### Evidence of Effectiveness")

        st.markdown(
            """
            - Statistically significant improvement
              in night order frequency.
            - Higher gross GMV per assigned customer.
            - Positive estimated treatment effect.
            - Evidence of customer responsiveness
              to delivery pricing.
            """
        )

    with right:

        st.markdown("### Commercial Considerations")

        st.markdown(
            """
            - Free delivery eliminates delivery fee revenue.
            - Incremental demand may not cover the subsidy.
            - Evaluate targeted incentives instead of
              universal free delivery.
            - Measure incremental contribution margin
              in future experiments.
            """
        )

    st.info(
        "Strategic recommendation: Avoid immediately "
        "scaling universal free night delivery. Test "
        "targeted free-delivery offers, minimum basket "
        "thresholds and city-specific incentives while "
        "measuring incremental contribution margin."
    )
    # -----------------------------------------
    # Experiment Novelty Effect
    # -----------------------------------------

    st.divider()

    st.subheader("Experiment Novelty Effect")

    st.caption(
        "Evaluating whether the free-delivery "
        "demand advantage persisted over time."
    )

    first_week = weekly_treatment_effect.iloc[0]
    last_week = weekly_treatment_effect.iloc[-1]

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Initial Demand Lift",
        f'{first_week["relative_order_lift_pct"]:.2f}%'
    )

    col2.metric(
        "Final Week Demand Lift",
        f'{last_week["relative_order_lift_pct"]:.2f}%'
    )

    col3.metric(
        "Novelty Test P-value",
        f'{novelty_result["p_value"]:.2e}'
    )

    st.warning(
        "The initial demand advantage of free delivery "
        "declined substantially throughout the experiment "
        "and was approximately zero by Week 8."
    )

    # Weekly demand lift chart

    fig_novelty = px.line(
        weekly_treatment_effect,
        x="experiment_week",
        y="relative_order_lift_pct",
        markers=True,
        title="Weekly Free-Delivery Demand Lift",
        labels={
            "experiment_week": "Experiment Week",
            "relative_order_lift_pct": "Order Frequency Lift (%)"
        }
    )

    fig_novelty.update_traces(
        line=dict(color="#22D3EE", width=3),
        marker=dict(size=9),
        text=weekly_treatment_effect[
            "relative_order_lift_pct"
        ].map(lambda x: f"{x:.2f}%"),
        textposition="top center",
        mode="lines+markers+text"
    )

    fig_novelty.add_hline(
        y=0,
        line_dash="dash",
        line_color="#94A3B8"
    )

    fig_novelty.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        height=420
    )

    fig_novelty.update_xaxes(dtick=1)

    st.plotly_chart(
        fig_novelty,
        use_container_width=True
    )

    # Weekly financial treatment effect

    fig_financial_effect = px.bar(
        weekly_treatment_effect,
        x="experiment_week",
        y="cm_difference_per_user",
        title="Weekly Financial Treatment Effect",
        labels={
            "experiment_week": "Experiment Week",
            "cm_difference_per_user":
                "Contribution Difference per User (INR)"
        }
    )

    fig_financial_effect.update_traces(
        marker_color="#EF4444",
        text=weekly_treatment_effect[
            "cm_difference_per_user"
        ].map(lambda x: f"₹{x:.2f}"),
        textposition="outside",
        cliponaxis=False
    )

    fig_financial_effect.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        height=420
    )

    fig_financial_effect.update_xaxes(dtick=1)

    st.plotly_chart(
        fig_financial_effect,
        use_container_width=True
    )

    st.caption(
        "Contribution margin excludes shared fixed "
        "store operating costs. Financial results "
        "follow the supplied cost-sheet revenue definition."
    )

    # Statistical evidence

    st.subheader("Novelty Effect — Statistical Evidence")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Difference in Frequency Change",
        f'{novelty_result["difference_in_change"]:.4f}'
    )

    col2.metric(
        "95% CI — Lower",
        f'{novelty_result["ci_lower_95"]:.4f}'
    )

    col3.metric(
        "95% CI — Upper",
        f'{novelty_result["ci_upper_95"]:.4f}'
    )

    st.info(
        "The decline in the treatment advantage is "
        "statistically significant and consistent with "
        "a novelty effect. However, the early and late "
        "comparison windows were selected after inspecting "
        "the results, so this analysis is exploratory."
    )

    with st.expander("View Weekly Experiment Data"):

        st.dataframe(
            weekly_treatment_effect.round(4),
            use_container_width=True,
            hide_index=True
        )

        st.download_button(
            label="Download Weekly Experiment Analysis",
            data=weekly_treatment_effect.to_csv(index=False),
            file_name="experiment_weekly_treatment_effect.csv",
            mime="text/csv"
        )
# ============================================================
# BUSINESS RECOMMENDATIONS
# ============================================================

elif page == "Interactive Performance Explorer":

    st.header("Interactive Performance Explorer")

    st.caption(
        "Explore demand, customer behaviour, delivery "
        "performance and profitability across multiple dimensions."
    )

    # Load enhanced dashboard dataset

    try:
        explorer_orders = load_enhanced_orders().copy()

    except Exception:
        st.error(
            "Unable to load the enhanced dashboard dataset."
        )
        st.stop()

    # --------------------------------------------------
    # INTERACTIVE FILTERS
    # --------------------------------------------------

    st.subheader("Performance Filters")

    cities = sorted(
        explorer_orders["city"].unique().tolist()
    )

    hour_bands = [
        "00:00-04:00",
        "04:00-08:00",
        "08:00-12:00",
        "12:00-16:00",
        "16:00-20:00",
        "20:00-00:00"
    ]

    weeks = list(range(1, 9))

    experiment_groups = [
        "control",
        "free_delivery"
    ]

    col1, col2 = st.columns(2)

    with col1:

        explorer_cities = st.multiselect(
            "Select Cities",
            options=cities,
            default=cities,
            key="explorer_cities"
        )

        explorer_weeks = st.multiselect(
            "Select Operating Weeks",
            options=weeks,
            default=weeks,
            format_func=lambda x: f"Week {x}",
            key="explorer_weeks"
        )

    with col2:

        explorer_hours = st.multiselect(
            "Select Hour Bands (IST)",
            options=hour_bands,
            default=hour_bands,
            key="explorer_hours"
        )

        explorer_groups = st.multiselect(
            "Select Experiment Groups",
            options=experiment_groups,
            default=experiment_groups,
            format_func=lambda x: (
                "Control"
                if x == "control"
                else "Free Delivery"
            ),
            key="explorer_groups"
        )

    if not all([
        explorer_cities,
        explorer_weeks,
        explorer_hours,
        explorer_groups
    ]):

        st.warning(
            "Select at least one option in every filter."
        )

        st.stop()

    filtered_orders = explorer_orders[
        explorer_orders["city"].isin(explorer_cities)
        & explorer_orders["hour_band"].isin(explorer_hours)
        & explorer_orders["experiment_week"].isin(explorer_weeks)
        & explorer_orders["experiment_group"].isin(explorer_groups)
    ].copy()

    # --------------------------------------------------
    # FIXED STORE COST ALLOCATION
    # --------------------------------------------------

    NIGHT_STORE_COST = 2300

    NIGHT_STORES_PER_CITY = {
        "Bengaluru": 4,
        "Mumbai": 4,
        "Gurugram": 4,
        "Hyderabad": 4
    }

    def calculate_explorer_fixed_cost(
        selected_cities,
        selected_weeks,
        selected_hours,
        selected_groups
    ):

        if "00:00-04:00" not in selected_hours:
            return 0.0

        total_fixed_cost = 0.0

        for city in selected_cities:

            for week in selected_weeks:

                city_week_night = explorer_orders[
                    explorer_orders["city"].eq(city)
                    & explorer_orders["experiment_week"].eq(week)
                    & explorer_orders["order_period"].eq("Night")
                ]

                full_cost = (
                    NIGHT_STORES_PER_CITY[city]
                    * 7
                    * NIGHT_STORE_COST
                )

                if len(selected_groups) == len(experiment_groups):

                    allocation_share = 1.0

                elif len(city_week_night) > 0:

                    allocation_share = (
                        city_week_night["experiment_group"]
                        .isin(selected_groups)
                        .mean()
                    )

                else:

                    allocation_share = (
                        len(selected_groups)
                        / len(experiment_groups)
                    )

                total_fixed_cost += (
                    full_cost * allocation_share
                )

        return total_fixed_cost

    # --------------------------------------------------
    # DYNAMIC KPI CALCULATIONS
    # --------------------------------------------------

    def calculate_explorer_metrics(
        data,
        fixed_cost
    ):

        total_orders = len(data)

        total_gmv = data["gmv"].sum()

        contribution_margin = (
            data["cm_before_store_cost"].sum()
            - fixed_cost
        )

        customer_frequency = (
            data.groupby("customer_id")
            .size()
        )

        repeat_rate = (
            customer_frequency.ge(2).mean() * 100
            if len(customer_frequency) > 0
            else np.nan
        )

        return {
            "Orders": total_orders,

            "GMV": total_gmv,

            "AOV": (
                total_gmv / total_orders
                if total_orders > 0
                else np.nan
            ),

            "Contribution Margin": contribution_margin,

            "Margin per Order": (
                contribution_margin / total_orders
                if total_orders > 0
                else np.nan
            ),

            "Repeat Rate (%)": repeat_rate,

            "On-Time (%)": (
                data["on_time"].mean() * 100
                if total_orders > 0
                else np.nan
            ),

            "Fixed Store Cost": fixed_cost
        }

    fixed_cost = calculate_explorer_fixed_cost(
        explorer_cities,
        explorer_weeks,
        explorer_hours,
        explorer_groups
    )

    metrics = calculate_explorer_metrics(
        filtered_orders,
        fixed_cost
    )

    def explorer_currency(value):

        return (
            format_currency(value)
            if pd.notna(value)
            else "N/A"
        )

    def explorer_percentage(value):

        return (
            f"{value:.2f}%"
            if pd.notna(value)
            else "N/A"
        )

    st.divider()

    st.subheader("Filtered Performance Overview")

    st.caption(
        f"{len(filtered_orders):,} matching orders "
        f"across {len(explorer_cities)} selected cities "
        f"and {len(explorer_weeks)} operating weeks."
    )

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Orders",
        f'{metrics["Orders"]:,}'
    )

    col2.metric(
        "Gross Merchandise Value",
        explorer_currency(metrics["GMV"])
    )

    col3.metric(
        "Average Order Value",
        explorer_currency(metrics["AOV"])
    )

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Contribution Margin per Order",
        explorer_currency(metrics["Margin per Order"])
    )

    col2.metric(
        "Repeat Purchase Rate",
        explorer_percentage(metrics["Repeat Rate (%)"])
    )

    col3.metric(
        "On-Time Delivery",
        explorer_percentage(metrics["On-Time (%)"])
    )

    st.caption(
        "Repeat rate measures the percentage of purchasing "
        "customers with at least two orders within the "
        "selected filters."
    )

    if filtered_orders.empty:

        st.warning(
            "No delivered orders match these filters. "
            "Applicable fixed operating costs are still included."
        )

    # --------------------------------------------------
    # FINANCIAL TRANSPARENCY
    # --------------------------------------------------

    st.divider()

    st.subheader("Filtered Unit Economics")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Contribution Before Store Costs",
        explorer_currency(
            filtered_orders["cm_before_store_cost"].sum()
        )
    )

    col2.metric(
        "Allocated Night Store Costs",
        explorer_currency(fixed_cost)
    )

    col3.metric(
        "Total Contribution Margin",
        explorer_currency(
            metrics["Contribution Margin"]
        )
    )

    with st.expander("View KPI Definitions and Cost Methodology"):

        st.markdown("""
        **Orders:** Cleaned delivered orders matching the filters.

        **GMV:** Gross merchandise value before refunds.

        **AOV:** Gross GMV divided by delivered orders.

        **Repeat rate:** Percentage of purchasing customers
        with at least two orders within the filtered population.

        **On-time delivery:** Percentage of delivered orders
        completed within their promised delivery time.

        **Net revenue:** 22% of GMV after discounts,
        plus delivery fees.

        **Contribution margin:** Net revenue minus rider,
        packaging and applicable night-store costs.

        **Fixed store costs:** INR 2,300 per enabled store
        per night, including nights with zero orders.

        **Experiment allocation:** Shared fixed costs are
        allocated proportionally to night order volumes
        within each city and week. If a city-week has no
        night orders, costs are divided equally across groups.

        This allocation is an accounting convention,
        not a causal estimate of experiment-specific costs.
        """)

    # --------------------------------------------------
    # CITY PERFORMANCE DRILL-DOWN
    # --------------------------------------------------

    st.divider()

    st.subheader("City Performance Drill-Down")

    city_records = []

    for city in explorer_cities:

        city_data = filtered_orders[
            filtered_orders["city"].eq(city)
        ]

        city_fixed_cost = calculate_explorer_fixed_cost(
            [city],
            explorer_weeks,
            explorer_hours,
            explorer_groups
        )

        city_metrics = calculate_explorer_metrics(
            city_data,
            city_fixed_cost
        )

        city_records.append({
            "City": city,
            **city_metrics
        })

    city_performance = pd.DataFrame(city_records)

    comparison_metric = st.selectbox(
        "Select Comparison Metric",
        options=[
            "Orders",
            "GMV",
            "AOV",
            "Contribution Margin",
            "Margin per Order",
            "Repeat Rate (%)",
            "On-Time (%)"
        ],
        key="explorer_comparison_metric"
    )

    fig_explorer_city = px.bar(
        city_performance,
        x="City",
        y=comparison_metric,
        color="City",
        color_discrete_sequence=[
            "#22D3EE",
            "#A78BFA",
            "#38BDF8",
            "#818CF8"
        ],
        text_auto=".2s",
        title=f"{comparison_metric} by City"
    )

    fig_explorer_city.update_layout(
        height=400,
        showlegend=False
    )

    fig_explorer_city.update_traces(
        textposition="outside"
    )

    st.plotly_chart(
        fig_explorer_city,
        use_container_width=True
    )

    st.dataframe(
        city_performance.round(2),
        use_container_width=True,
        hide_index=True
    )

    # --------------------------------------------------
    # DETAILED CITY EXPLORATION
    # --------------------------------------------------

    st.divider()

    st.subheader("Detailed City Exploration")

    drill_city = st.selectbox(
        "Select City to Explore",
        options=explorer_cities,
        key="explorer_drill_city"
    )

    drill_orders = filtered_orders[
        filtered_orders["city"].eq(drill_city)
    ].copy()

    hourly_records = []

    for band in explorer_hours:

        band_data = drill_orders[
            drill_orders["hour_band"].eq(band)
        ]

        band_fixed_cost = calculate_explorer_fixed_cost(
            [drill_city],
            explorer_weeks,
            [band],
            explorer_groups
        )

        band_metrics = calculate_explorer_metrics(
            band_data,
            band_fixed_cost
        )

        hourly_records.append({
            "Hour Band": band,
            **band_metrics
        })

    hourly_performance = pd.DataFrame(hourly_records)

    fig_explorer_hour = px.bar(
        hourly_performance,
        x="Hour Band",
        y=comparison_metric,
        text_auto=".2s",
        title=f"{drill_city}: {comparison_metric} by Hour Band",
        color_discrete_sequence=["#22D3EE"],
        category_orders={
            "Hour Band": hour_bands
        }
    )

    fig_explorer_hour.update_layout(
        height=400
    )

    fig_explorer_hour.update_traces(
        textposition="outside"
    )

    st.plotly_chart(
        fig_explorer_hour,
        use_container_width=True
    )

    st.dataframe(
        hourly_performance.round(2),
        use_container_width=True,
        hide_index=True
    )

    # --------------------------------------------------
    # WEEKLY PERFORMANCE
    # --------------------------------------------------

    st.divider()

    st.subheader("Weekly Performance Trends")

    weekly_records = []

    for week in sorted(explorer_weeks):

        week_data = drill_orders[
            drill_orders["experiment_week"].eq(week)
        ]

        week_fixed_cost = calculate_explorer_fixed_cost(
            [drill_city],
            [week],
            explorer_hours,
            explorer_groups
        )

        week_metrics = calculate_explorer_metrics(
            week_data,
            week_fixed_cost
        )

        weekly_records.append({
            "Week": week,
            **week_metrics
        })

    weekly_performance = pd.DataFrame(weekly_records)

    fig_explorer_week = px.line(
        weekly_performance,
        x="Week",
        y=comparison_metric,
        markers=True,
        title=f"{drill_city}: Weekly {comparison_metric}",
        color_discrete_sequence=["#A78BFA"]
    )

    fig_explorer_week.update_layout(
        height=380
    )

    fig_explorer_week.update_xaxes(
        dtick=1
    )

    st.plotly_chart(
        fig_explorer_week,
        use_container_width=True
    )

    st.dataframe(
        weekly_performance.round(2),
        use_container_width=True,
        hide_index=True
    )

    # --------------------------------------------------
    # AGGREGATED DATA EXPORT
    # --------------------------------------------------

    st.divider()

    st.subheader("Export Filtered Insights")

    col1, col2, col3 = st.columns(3)

    with col1:

        st.download_button(
            "Download City Analysis",
            data=city_performance.to_csv(index=False),
            file_name="filtered_city_performance.csv",
            mime="text/csv"
        )

    with col2:

        st.download_button(
            "Download Hour Band Analysis",
            data=hourly_performance.to_csv(index=False),
            file_name="filtered_hour_performance.csv",
            mime="text/csv"
        )

    with col3:

        st.download_button(
            "Download Weekly Analysis",
            data=weekly_performance.to_csv(index=False),
            file_name="filtered_weekly_performance.csv",
            mime="text/csv"
        )

elif page == "Business Recommendations":

    st.header("Business Recommendations")

    st.caption(
        "Translating analytical findings into strategic "
        "decisions and actionable business priorities."
    )

    # --------------------------------------------------------
    # Executive Strategic Verdict
    # --------------------------------------------------------

    st.subheader("Executive Strategic Verdict")

    st.warning(
        "STRATEGIC VERDICT | Continue night delivery "
        "selectively, optimise existing operations and "
        "avoid immediate large-scale expansion."
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Demand Validation",
        "Established"
    )

    col2.metric(
        "Customer Acceptance",
        "Strong"
    )

    col3.metric(
        "Financial Sustainability",
        "Not Achieved"
    )

    col4.metric(
        "Expansion Strategy",
        "Selective"
    )

    st.markdown(
        """
        Night Owl demonstrates meaningful customer demand,
        strong repeat purchase behaviour and relatively
        high service-level compliance.

        However, current order volumes and contribution
        margins remain insufficient to cover fixed night
        operating costs across all four cities.

        The immediate strategic objective should therefore
        be **financial sustainability rather than geographic
        expansion**.
        """
    )

    st.divider()

    # --------------------------------------------------------
    # Evidence Behind the Decision
    # --------------------------------------------------------

    st.subheader("Evidence Behind the Decision")

    evidence_col1, evidence_col2 = st.columns(2)

    with evidence_col1:

        st.markdown("#### Business Strengths")

        st.success(
            "Demand Validation | 29,343 night orders "
            "represent 16.89% of total post-launch orders."
        )

        st.success(
            "Customer Acceptance | Night repeat purchase "
            "rate reaches 85.72%."
        )

        st.success(
            "Service Reliability | 80.31% of night "
            "orders meet their promised delivery time."
        )

        st.success(
            "Promotional Responsiveness | Free delivery "
            "increases night orders per assigned user "
            "by 14.85%."
        )

    with evidence_col2:

        st.markdown("#### Business Risks")

        st.error(
            "Financial Loss | Night operations generate "
            "a negative contribution margin of ₹6.32L."
        )

        st.error(
            "Lower Basket Value | Night average order "
            "value is 17.42% below daytime orders."
        )

        st.error(
            "Refund Exposure | Night refund rate "
            "reaches 4.62%, compared with 2.99% "
            "during the day."
        )

        st.error(
            "Promotion Economics | Additional demand "
            "may not compensate for waived delivery fees."
        )

    st.divider()

    # --------------------------------------------------------
    # City Decision Matrix
    # --------------------------------------------------------

    st.subheader("City Decision Matrix")

    st.caption(
        "Prioritise markets according to financial "
        "performance and proximity to break-even."
    )

    decision_matrix = break_even_summary.copy()

    decision_matrix["readiness_pct"] = (
        decision_matrix["avg_orders_per_store_night"]
        / decision_matrix["minimum_required_orders"]
        * 100
    )

    decision_matrix = decision_matrix.sort_values(
        "readiness_pct",
        ascending=False
    )

    city_strategies = {

        "Bengaluru": {
            "decision": "OPTIMISE & PRIORITISE",
            "priority": "Priority 1",
            "action": (
                "Close the remaining demand gap and "
                "improve contribution per order."
            ),
            "color": "#2DD4BF"
        },

        "Mumbai": {
            "decision": "CONTINUE CONDITIONALLY",
            "priority": "Priority 2",
            "action": (
                "Improve order density and reduce "
                "night operating costs."
            ),
            "color": "#22D3EE"
        },

        "Hyderabad": {
            "decision": "REASSESS OPERATIONS",
            "priority": "Priority 3",
            "action": (
                "Evaluate store consolidation and "
                "targeted operating hours."
            ),
            "color": "#FBBF24"
        },

        "Gurugram": {
            "decision": "REASSESS OPERATIONS",
            "priority": "Priority 3",
            "action": (
                "Review store-level demand and "
                "restructure night operations."
            ),
            "color": "#FB7185"
        }
    }

    for _, city_row in decision_matrix.iterrows():

        city_name = city_row["city"]

        strategy = city_strategies[city_name]

        readiness = city_row["readiness_pct"]

        current_orders = city_row[
            "avg_orders_per_store_night"
        ]

        required_orders = city_row[
            "minimum_required_orders"
        ]

        city_margin = city_row[
            "total_contribution_margin"
        ]

        st.html(
            f"""
            <div style="
                background:{CARD_COLOR};
                border:1px solid {BORDER_COLOR};
                border-left:4px solid {strategy['color']};
                border-radius:12px;
                padding:24px;
                margin-bottom:16px;
            ">

                <div style="
                    color:{strategy['color']};
                    font-size:12px;
                    font-weight:700;
                    letter-spacing:2px;
                ">
                    {strategy['priority'].upper()}
                </div>

                <h2 style="
                    color:{TEXT_COLOR};
                    margin:8px 0;
                ">
                    {city_name}
                </h2>

                <div style="
                    color:{strategy['color']};
                    font-size:15px;
                    font-weight:700;
                    margin-bottom:18px;
                ">
                    {strategy['decision']}
                </div>

                <div style="
                    display:flex;
                    flex-wrap:wrap;
                    gap:40px;
                    margin-bottom:18px;
                ">

                    <div>
                        <small>Break-Even Readiness</small>
                        <h3>{readiness:.1f}%</h3>
                    </div>

                    <div>
                        <small>Current Orders / Store / Night</small>
                        <h3>{current_orders:.2f}</h3>
                    </div>

                    <div>
                        <small>Required Orders</small>
                        <h3>{required_orders:.0f}</h3>
                    </div>

                    <div>
                        <small>Contribution Margin</small>
                        <h3 style="color:#FB7185;">
                            {format_currency(city_margin)}
                        </h3>
                    </div>

                </div>

                <div style="
                    background:{BORDER_COLOR};
                    height:8px;
                    border-radius:8px;
                    overflow:hidden;
                ">
                    <div style="
                        width:{min(readiness, 100):.1f}%;
                        background:{strategy['color']};
                        height:8px;
                        border-radius:8px;
                    ">
                    </div>
                </div>

                <p style="
                    margin-top:18px;
                    margin-bottom:0;
                    color:{TEXT_COLOR};
                ">
                    <strong>Recommended Action:</strong>
                    {strategy['action']}
                </p>

                       </div>
            """
        )

    st.caption(
        "Break-even readiness compares current average "
        "orders per store per night with the minimum "
        "whole-order break-even requirement. Strategic "
        "priorities are recommendations, not observed outcomes."
    )

    st.divider()

    # --------------------------------------------------------
    # Strategic Priority Framework
    # --------------------------------------------------------

    st.subheader("Strategic Priority Framework")

    st.caption(
        "Prioritise business interventions according to "
        "financial impact and operational urgency."
    )

    strategic_priorities = [

        {
            "number": "01",
            "title": "Improve Unit Economics",
            "priority": "CRITICAL PRIORITY",
            "color": "#FB7185",
            "evidence": (
                "Night operations generate a contribution "
                "loss of ₹21.52 per order."
            ),
            "action": (
                "Increase basket value, improve contribution "
                "per order and reduce fixed operating costs."
            ),
            "impact": "Financial sustainability"
        },

        {
            "number": "02",
            "title": "Optimise City Operations",
            "priority": "HIGH PRIORITY",
            "color": "#FBBF24",
            "evidence": (
                "Bengaluru is closest to break-even, while "
                "Hyderabad and Gurugram remain below "
                "50% readiness."
            ),
            "action": (
                "Prioritise Bengaluru and Mumbai. Evaluate "
                "store consolidation and operating hours "
                "in weaker markets."
            ),
            "impact": "Operating efficiency"
        },

        {
            "number": "03",
            "title": "Reduce Refund Leakage",
            "priority": "HIGH PRIORITY",
            "color": "#22D3EE",
            "evidence": (
                "Night refunds account for ₹3.79L "
                "in lost merchandise value."
            ),
            "action": (
                "Investigate refund causes, improve order "
                "accuracy and strengthen fulfilment quality."
            ),
            "impact": "GMV protection"
        },

        {
            "number": "04",
            "title": "Optimise Customer Incentives",
            "priority": "HIGH PRIORITY",
            "color": "#A78BFA",
            "evidence": (
                "Free delivery increases night orders "
                "per assigned user by 14.85%, but "
                "commercial viability remains uncertain."
            ),
            "action": (
                "Test targeted promotions, minimum basket "
                "thresholds and customer-specific incentives."
            ),
            "impact": "Sustainable customer growth"
        }
    ]

    for priority in strategic_priorities:

        st.html(
            f"""
            <div style="
                background:{CARD_COLOR};
                border:1px solid {BORDER_COLOR};
                border-left:4px solid {priority['color']};
                border-radius:12px;
                padding:24px;
                margin-bottom:16px;
            ">

                <div style="
                    display:flex;
                    align-items:center;
                    gap:20px;
                ">

                    <div style="
                        font-size:36px;
                        font-weight:800;
                        color:{priority['color']};
                    ">
                        {priority['number']}
                    </div>

                    <div>
                        <div style="
                            color:{priority['color']};
                            font-size:11px;
                            font-weight:700;
                            letter-spacing:2px;
                        ">
                            {priority['priority']}
                        </div>

                        <h3 style="
                            color:{TEXT_COLOR};
                            margin:6px 0;
                        ">
                            {priority['title']}
                        </h3>
                    </div>

                </div>

                <p style="
                    color:{TEXT_COLOR};
                    margin-top:18px;
                ">
                    <strong>Analytical Evidence:</strong>
                    {priority['evidence']}
                </p>

                <p style="color:{TEXT_COLOR};">
                    <strong>Recommended Action:</strong>
                    {priority['action']}
                </p>

                <div style="
                    color:{priority['color']};
                    font-size:13px;
                    font-weight:600;
                ">
                    EXPECTED IMPACT: {priority['impact']}
                </div>

            </div>
            """
        )

    st.divider()

    # --------------------------------------------------------
    # Financial Sustainability Roadmap
    # --------------------------------------------------------

    st.subheader("Financial Sustainability Roadmap")

    st.caption(
        "Quantify the demand growth required to achieve "
        "break-even under existing unit economics."
    )

    growth_roadmap = break_even_summary.copy()

    growth_roadmap["demand_growth_needed"] = (
        (
            growth_roadmap["minimum_required_orders"]
            / growth_roadmap["avg_orders_per_store_night"]
        ) - 1
    ) * 100

    growth_roadmap = growth_roadmap.sort_values(
        "demand_growth_needed",
        ascending=True
    )

    fig = go.Figure()

    fig.add_trace(
        go.Bar(
            x=growth_roadmap["demand_growth_needed"],
            y=growth_roadmap["city"],
            orientation="h",
            marker_color=[
                city_strategies[city]["color"]
                for city in growth_roadmap["city"]
            ],
            text=[
                f"{value:.2f}%"
                for value in
                growth_roadmap["demand_growth_needed"]
            ],
            textposition="outside",
            cliponaxis=False,
            hovertemplate=(
                "<b>%{y}</b><br>"
                "Required Demand Growth: %{x:.2f}%"
                "<extra></extra>"
            )
        )
    )

    fig.update_layout(
        template="aurora",
        height=360,
        paper_bgcolor=CARD_COLOR,
        plot_bgcolor=CARD_COLOR,
        showlegend=False,
        bargap=0.35,

        xaxis_title="Required Demand Growth (%)",
        yaxis_title=None,

        xaxis=dict(
            range=[
                0,
                growth_roadmap[
                    "demand_growth_needed"
                ].max() * 1.25
            ],
            ticksuffix="%",
            showgrid=True,
            gridcolor=BORDER_COLOR,
            zeroline=False
        ),

        yaxis=dict(
            autorange="reversed",
            showgrid=False
        ),

        margin=dict(
            l=20,
            r=40,
            t=30,
            b=50
        )
    )

    fig.update_traces(
        marker_line_width=0,
        textfont=dict(
            color=TEXT_COLOR,
            size=13
        )
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.caption(
        "Required demand growth assumes unchanged "
        "contribution per order and fixed operating costs. "
        "The target uses the minimum whole-order "
        "break-even requirement."
    )

    st.info(
        "Financial insight: Bengaluru presents the most "
        "achievable near-term break-even opportunity. "
        "Hyderabad and Gurugram require substantially "
        "greater demand growth or structural cost improvements."
    )

    st.markdown("#### Financial Improvement Levers")

    lever1, lever2, lever3 = st.columns(3)

    with lever1:

        st.markdown("##### 01 | Demand Growth")

        st.markdown(
            """
            - Target existing night customers.
            - Improve customer purchase frequency.
            - Focus marketing on high-demand locations.
            - Increase order density per store.
            """
        )

    with lever2:

        st.markdown("##### 02 | Cost Optimisation")

        st.markdown(
            """
            - Align rider allocation with hourly demand.
            - Evaluate store-level operating costs.
            - Assess low-demand operating hours.
            - Review underperforming stores.
            """
        )

    with lever3:

        st.markdown("##### 03 | Margin Improvement")

        st.markdown(
            """
            - Encourage larger basket values.
            - Reduce avoidable refunds.
            - Test minimum order thresholds.
            - Control promotional expenditure.
            """
        )

    st.success(
        "Decision Support | Use the What-If Profitability "
        "Simulator to evaluate combined demand, cost "
        "and contribution margin scenarios before "
        "implementing operational changes."
    )

    st.divider()

    # --------------------------------------------------------
    # Free-Delivery Strategy
    # --------------------------------------------------------

    st.subheader("Free-Delivery Strategy")

    st.caption(
        "Balance customer acquisition and demand growth "
        "against promotional expenditure."
    )

    promo1, promo2 = st.columns(2)

    with promo1:

        st.markdown("#### Recommended Approach")

        st.markdown(
            """
            - Target promotions at selected customer segments.
            - Test minimum basket value requirements.
            - Prioritise markets closer to break-even.
            - Measure incremental contribution margin.
            - Maintain a control group in future experiments.
            """
        )

    with promo2:

        st.markdown("#### Practices to Avoid")

        st.markdown(
            """
            - Permanent blanket free delivery.
            - Expansion based solely on order growth.
            - Ignoring delivery fee revenue losses.
            - Treating statistical significance as profitability.
            - Scaling promotions without financial validation.
            """
        )

    st.warning(
        "PROMOTIONAL DECISION | Do not introduce permanent "
        "free delivery across all markets until incremental "
        "contribution is sufficient to offset promotional costs."
    )

    st.divider()
    # --------------------------------------------------------
    # 30-60-90 Day Action Plan
    # --------------------------------------------------------

    st.subheader("30-60-90 Day Action Plan")

    st.caption(
        "A phased implementation roadmap for improving "
        "the financial sustainability of Night Owl."
    )

    action_plan = [

        {
            "phase": "PHASE 01",
            "timeline": "Days 1–30",
            "title": "Diagnose & Stabilise",
            "color": "#22D3EE",
            "owner": "Operations & Analytics",
            "actions": [
                "Identify underperforming stores and operating hours.",
                "Investigate the root causes of night refunds.",
                "Review rider allocation against hourly demand.",
                "Establish weekly city-level profitability monitoring.",
                "Avoid large-scale expansion and blanket promotions."
            ],
            "outcome": (
                "Establish operational baselines and identify "
                "the largest cost and revenue improvement opportunities."
            )
        },

        {
            "phase": "PHASE 02",
            "timeline": "Days 31–60",
            "title": "Optimise & Experiment",
            "color": "#A78BFA",
            "owner": "Growth, Finance & Operations",
            "actions": [
                "Pilot basket-building incentives in Bengaluru.",
                "Test targeted promotions in selected customer segments.",
                "Optimise operating costs in Bengaluru and Mumbai.",
                "Evaluate store consolidation in weaker markets.",
                "Measure incremental contribution from each intervention."
            ],
            "outcome": (
                "Identify interventions that improve demand "
                "without compromising contribution margin."
            )
        },

        {
            "phase": "PHASE 03",
            "timeline": "Days 61–90",
            "title": "Evaluate & Scale Selectively",
            "color": "#2DD4BF",
            "owner": "Leadership & Finance",
            "actions": [
                "Review city-level break-even performance.",
                "Scale financially successful operational improvements.",
                "Discontinue commercially unsuccessful promotions.",
                "Reassess Hyderabad and Gurugram operations.",
                "Approve expansion only after financial validation."
            ],
            "outcome": (
                "Establish an evidence-backed decision on "
                "continuation, restructuring or selective expansion."
            )
        }
    ]

    for phase in action_plan:

        action_items = "".join(
            f"<li style='margin-bottom:8px;'>{action}</li>"
            for action in phase["actions"]
        )

        st.html(
            f"""
            <div style="
                background:{CARD_COLOR};
                border:1px solid {BORDER_COLOR};
                border-left:4px solid {phase['color']};
                border-radius:12px;
                padding:24px;
                margin-bottom:16px;
                color:{TEXT_COLOR};
            ">

                <div style="
                    color:{phase['color']};
                    font-size:12px;
                    font-weight:700;
                    letter-spacing:2px;
                ">
                    {phase['phase']} | {phase['timeline']}
                </div>

                <h2 style="
                    color:{TEXT_COLOR};
                    margin:10px 0;
                ">
                    {phase['title']}
                </h2>

                <p style="color:{phase['color']};">
                    <strong>Responsible Teams:</strong>
                    {phase['owner']}
                </p>

                <ul style="padding-left:20px;">
                    {action_items}
                </ul>

                <div style="
                    border-top:1px solid {BORDER_COLOR};
                    padding-top:14px;
                    margin-top:18px;
                ">
                    <strong>Expected Outcome:</strong>
                    {phase['outcome']}
                </div>

            </div>
            """
        )

    st.caption(
        "The implementation timeline, responsible teams "
        "and expected outcomes are proposed recommendations."
    )

    st.divider()

    # --------------------------------------------------------
    # Success Monitoring Framework
    # --------------------------------------------------------

    st.subheader("Success Monitoring Framework")

    st.caption(
        "Track measurable indicators to evaluate "
        "the effectiveness of strategic interventions."
    )

    monitoring_framework = pd.DataFrame([

        {
            "Performance Indicator": "Night Contribution Margin",
            "Current Baseline": "-₹6.32L",
            "Proposed Target": "Non-negative over a comparable period",
            "Frequency": "Weekly",
            "Responsible Team": "Finance"
        },

        {
            "Performance Indicator": "Contribution per Order",
            "Current Baseline": "-₹21.52",
            "Proposed Target": "₹0 or higher",
            "Frequency": "Weekly",
            "Responsible Team": "Finance"
        },

        {
            "Performance Indicator": "Break-Even Readiness",
            "Current Baseline": "47.7%–95.6%",
            "Proposed Target": "100% in priority markets",
            "Frequency": "Weekly",
            "Responsible Team": "Operations"
        },

        {
            "Performance Indicator": "Night Average Order Value",
            "Current Baseline": "₹475.08",
            "Proposed Target": "₹500 or higher",
            "Frequency": "Weekly",
            "Responsible Team": "Growth"
        },

        {
            "Performance Indicator": "Night Refund Rate",
            "Current Baseline": "4.62%",
            "Proposed Target": "3.00% or lower",
            "Frequency": "Weekly",
            "Responsible Team": "Quality Assurance"
        },

        {
            "Performance Indicator": "Night On-Time Delivery",
            "Current Baseline": "80.31%",
            "Proposed Target": "85% or higher",
            "Frequency": "Daily",
            "Responsible Team": "Operations"
        },

        {
            "Performance Indicator": "Average Week 1 Retention",
            "Current Baseline": "32.35%",
            "Proposed Target": "35% or higher",
            "Frequency": "Weekly",
            "Responsible Team": "Customer Growth"
        },

        {
            "Performance Indicator": "Promotion Financial Impact",
            "Current Baseline": "Scenario-dependent",
            "Proposed Target": "Positive incremental contribution",
            "Frequency": "Per Experiment",
            "Responsible Team": "Growth & Finance"
        }

    ])

    st.dataframe(
        monitoring_framework,
        hide_index=True,
        use_container_width=True
    )

    st.caption(
        "Targets are proposed management benchmarks, "
        "not forecasts or statistically validated thresholds. "
        "Financial comparisons should use equivalent "
        "reporting periods and consistent metric definitions."
    )

    st.divider()

    # --------------------------------------------------------
    # Expansion Decision Criteria
    # --------------------------------------------------------

    st.subheader("Expansion Decision Criteria")

    st.caption(
        "Proposed decision gates for future investment "
        "in night delivery operations."
    )

    gate1, gate2, gate3 = st.columns(3)

    with gate1:

        st.success("GO | Selective Expansion")

        st.markdown(
            """
            - Positive contribution margin.
            - Sustained break-even performance.
            - Stable customer demand.
            - Acceptable delivery and refund performance.
            - Financially validated promotional strategy.
            """
        )

    with gate2:

        st.warning("HOLD | Continue Optimisation")

        st.markdown(
            """
            - Improving financial performance.
            - Break-even remains achievable.
            - Operational improvements are ongoing.
            - Customer demand remains meaningful.
            - Additional validation is required.
            """
        )

    with gate3:

        st.error("REASSESS | Restructure Operations")

        st.markdown(
            """
            - Persistent contribution losses.
            - Significant break-even demand gap.
            - Weak response to improvement initiatives.
            - Unsustainable operating costs.
            - Limited evidence of financial recovery.
            """
        )

    st.info(
        "Management should review these decision gates "
        "after the proposed 90-day optimisation period "
        "using updated operational and financial evidence."
    )

    st.divider()

    # --------------------------------------------------------
    # Download Strategic Action Plan
    # --------------------------------------------------------

    st.subheader("Strategic Planning Resources")

    action_plan_export = pd.DataFrame([

        {
            "Phase": phase["phase"],
            "Timeline": phase["timeline"],
            "Objective": phase["title"],
            "Responsible Teams": phase["owner"],
            "Action": action,
            "Expected Outcome": phase["outcome"]
        }

        for phase in action_plan
        for action in phase["actions"]

    ])

    download1, download2 = st.columns(2)

    with download1:

        st.download_button(
            label="Download Strategic Action Plan",
            data=action_plan_export.to_csv(
                index=False
            ).encode("utf-8-sig"),
            file_name="night_owl_strategic_action_plan.csv",
            mime="text/csv"
        )

    with download2:

        st.download_button(
            label="Download KPI Monitoring Framework",
            data=monitoring_framework.to_csv(
                index=False
            ).encode("utf-8-sig"),
            file_name="night_owl_monitoring_framework.csv",
            mime="text/csv"
        )

    st.divider()

    # --------------------------------------------------------
    # Final Business Conclusion
    # --------------------------------------------------------

    st.subheader("Final Business Conclusion")

    st.html(
        f"""
        <div style="
            background:linear-gradient(
                135deg,
                {CARD_COLOR},
                #102B3B
            );
            border:1px solid {BORDER_COLOR};
            border-radius:16px;
            padding:32px;
            color:{TEXT_COLOR};
        ">

            <div style="
                color:#22D3EE;
                font-size:12px;
                font-weight:700;
                letter-spacing:3px;
            ">
                NIGHT OWL | STRATEGIC CONCLUSION
            </div>

            <h1 style="
                color:{TEXT_COLOR};
                margin-top:16px;
                font-size:30px;
            ">
                Demand is Proven.
                <span style="color:#A78BFA;">
                    Profitability is the Next Challenge.
                </span>
            </h1>

            <p style="line-height:1.8;">
                Night Owl has demonstrated meaningful customer
                demand and strong repeat purchase behaviour.
                However, lower basket values, elevated refunds
                and fixed operating costs prevent the initiative
                from achieving financial sustainability.
            </p>

            <p style="line-height:1.8;">
                Bengaluru offers the strongest near-term
                break-even opportunity, followed by Mumbai.
                Hyderabad and Gurugram require deeper
                operational and financial reassessment.
            </p>

            <p style="line-height:1.8;">
                The free-delivery experiment demonstrates
                statistically significant demand improvement,
                but commercial profitability must be validated
                before promotional expansion.
            </p>

            <div style="
                border-top:1px solid {BORDER_COLOR};
                margin-top:24px;
                padding-top:24px;
            ">

                <div style="
                    color:#2DD4BF;
                    font-size:12px;
                    font-weight:700;
                    letter-spacing:2px;
                ">
                    FINAL RECOMMENDATION
                </div>

                <h2 style="
                    color:{TEXT_COLOR};
                    margin-top:12px;
                ">
                    Continue Selectively.
                    Optimise Aggressively.
                    Expand Responsibly.
                </h2>

                <p style="line-height:1.8;">
                    Prioritise sustainable unit economics,
                    evidence-based operational improvements
                    and financially disciplined customer growth
                    before committing to large-scale expansion.
                </p>

            </div>

        </div>
        """
    )

    st.caption(
        "Strategic conclusions are based on the available "
        "post-launch analysis from 28 September to "
        "22 November 2026."
    )

    st.divider()

    st.html(
        f"""
        <div style="
            text-align:center;
            padding:30px 10px;
            color:{TEXT_COLOR};
        ">

            <div style="
                color:#22D3EE;
                font-size:12px;
                letter-spacing:4px;
                font-weight:700;
            ">
                ZIPPTO
            </div>

            <h3 style="margin:12px 0;">
                Beyond Midnight. Driven by Data.
            </h3>

            <p style="opacity:0.7;">
    Night Owl Intelligence
</p>

            <p style="
                opacity:0.6;
                font-size:12px;
            ">
                Developed by Rohit Dandge
            </p>

        </div>
        """
    )    
# Remaining dashboard sections

else:

    st.header(page)

    st.info(
        "Dashboard section under development."
    )