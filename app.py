import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="EV Battery Intelligence",
    page_icon="🔋",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ============================================================
# SESSION STATE
# ============================================================

if "theme" not in st.session_state:
    st.session_state.theme = "Dark"

if "history" not in st.session_state:
    st.session_state.history = []

if "last_soh" not in st.session_state:
    st.session_state.last_soh = 86.0


# ============================================================
# THEME CHANGER
# ============================================================

st.sidebar.markdown("## 🎨 Appearance")

theme_toggle = st.sidebar.toggle(
    "☀️ Light Mode",
    value=st.session_state.theme == "Light"
)

st.session_state.theme = "Light" if theme_toggle else "Dark"

DARK = st.session_state.theme == "Dark"


# ============================================================
# THEME COLORS
# ============================================================

if DARK:

    BG = "#0b1220"
    SIDEBAR = "#111c2e"
    CARD = "#172438"
    TEXT = "#ffffff"
    SECONDARY = "#cbd5e1"
    ACCENT = "#38e5b5"
    BORDER = "#334155"
    INPUT_BG = "#172438"
    GRID = "#334155"

    PLOT_TEMPLATE = "plotly_dark"

else:

    BG = "#f1f5f9"
    SIDEBAR = "#ffffff"
    CARD = "#ffffff"
    TEXT = "#172033"
    SECONDARY = "#475569"
    ACCENT = "#059669"
    BORDER = "#cbd5e1"
    INPUT_BG = "#ffffff"
    GRID = "#e2e8f0"

    PLOT_TEMPLATE = "plotly_white"


# ============================================================
# CUSTOM CSS
# ============================================================

st.markdown(f"""
<style>

/* MAIN APPLICATION */

.stApp {{
    background-color: {BG};
    color: {TEXT};
}}

/* ALL TEXT */

.stApp p,
.stApp span,
.stApp label,
.stApp li,
.stApp h1,
.stApp h2,
.stApp h3,
.stApp h4,
.stApp strong,
.stApp small {{
    color: {TEXT};
}}

/* SIDEBAR */

[data-testid="stSidebar"] {{
    background-color: {SIDEBAR};
}}

[data-testid="stSidebar"] * {{
    color: {TEXT};
}}

/* SIDEBAR RADIO */

[data-testid="stSidebar"] label {{
    color: {TEXT} !important;
}}

/* INPUT FIELDS */

.stNumberInput input,
.stTextInput input,
.stTextArea textarea {{
    background-color: {INPUT_BG} !important;
    color: {TEXT} !important;
    border: 1px solid {BORDER} !important;
    border-radius: 8px;
}}

/* SELECT BOX */

.stSelectbox div[data-baseweb="select"] {{
    background-color: {INPUT_BG};
    color: {TEXT};
}}

/* METRIC CARDS */

[data-testid="stMetric"] {{
    background-color: {CARD};
    padding: 18px;
    border-radius: 12px;
    border: 1px solid {BORDER};
}}

/* METRIC VALUES */

[data-testid="stMetricValue"] {{
    color: {ACCENT} !important;
}}

[data-testid="stMetricLabel"] {{
    color: {SECONDARY} !important;
}}

/* CUSTOM DASHBOARD CARDS */

.metric-card {{
    background-color: {CARD};
    padding: 22px;
    border-radius: 12px;
    border: 1px solid {BORDER};
    text-align: center;
}}

.metric-value {{
    font-size: 28px;
    font-weight: bold;
    color: {ACCENT} !important;
}}

.metric-label {{
    font-size: 14px;
    color: {SECONDARY} !important;
}}

/* HEADINGS */

h1, h2, h3 {{
    color: {ACCENT} !important;
}}

/* BUTTONS */

.stButton > button {{
    background-color: {ACCENT};
    color: #ffffff !important;
    border-radius: 8px;
    border: none;
    height: 45px;
    font-weight: bold;
}}

.stButton > button p {{
    color: #ffffff !important;
}}

.stButton > button:hover {{
    opacity: 0.85;
    border: 1px solid {ACCENT};
}}

/* DOWNLOAD BUTTON */

.stDownloadButton button {{
    background-color: {ACCENT};
    color: white !important;
}}

/* DATAFRAME */

[data-testid="stDataFrame"] {{
    border: 1px solid {BORDER};
    border-radius: 10px;
}}

/* DIVIDER */

hr {{
    border-color: {BORDER};
}}

/* CAPTIONS */

.stCaption {{
    color: {SECONDARY} !important;
}}

/* ALERT BOX TEXT */

.stAlert p {{
    color: inherit !important;
}}

</style>
""", unsafe_allow_html=True)


# ============================================================
# PLOTLY THEME FUNCTION
# ============================================================

def apply_chart_theme(fig, height=350):

    fig.update_layout(
        template=PLOT_TEMPLATE,
        paper_bgcolor=CARD,
        plot_bgcolor=CARD,
        font=dict(
            color=TEXT,
            family="Arial"
        ),
        title_font=dict(
            color=ACCENT
        ),
        height=height,
        margin=dict(l=30, r=30, t=60, b=40),
        xaxis=dict(
            gridcolor=GRID,
            zerolinecolor=GRID
        ),
        yaxis=dict(
            gridcolor=GRID,
            zerolinecolor=GRID
        )
    )

    return fig


# ============================================================
# SOH CALCULATION
# ============================================================

def calculate_soh(capacity, nominal, resistance, cycles):

    if nominal <= 0:
        return 0

    capacity_soh = (capacity / nominal) * 100

    resistance_penalty = max(
        0,
        (resistance - 30) * 0.12
    )

    cycle_penalty = max(
        0,
        (cycles - 500) * 0.008
    )

    soh = (
        capacity_soh
        - resistance_penalty
        - cycle_penalty
    )

    return max(0, min(100, soh))


# ============================================================
# SIDEBAR NAVIGATION
# ============================================================

st.sidebar.markdown("---")

st.sidebar.markdown("""
# 🔋 EV INTELLIGENCE

### Smart Battery Monitoring
""")

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Dashboard",
        "Battery Monitoring",
        "AI Health Prediction",
        "Anomaly Detection",
        "Second-Life Evaluation",
        "Solar Energy Planner",
        "Project Information"
    ]
)

st.sidebar.markdown("---")

st.sidebar.success("SYSTEM STATUS: ONLINE")

st.sidebar.caption(
    "AI + IoT + MACHINE LEARNING"
)


# ============================================================
# MAIN HEADER
# ============================================================

st.markdown("""
# ⚡ AI-POWERED SECOND-LIFE EV BATTERY INTELLIGENCE

### Smart Battery Monitoring & Sustainable Energy Recovery System
""")

st.markdown("---")


# ============================================================
# 1. DASHBOARD
# ============================================================

if page == "Dashboard":

    st.subheader("📊 Battery System Dashboard")

    col1, col2, col3, col4 = st.columns(4)

    with col1:

        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">Battery Voltage</div>
            <div class="metric-value">3.70 V</div>
        </div>
        """, unsafe_allow_html=True)

    with col2:

        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">Temperature</div>
            <div class="metric-value">30 °C</div>
        </div>
        """, unsafe_allow_html=True)

    with col3:

        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">Battery Current</div>
            <div class="metric-value">1.20 A</div>
        </div>
        """, unsafe_allow_html=True)

    with col4:

        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">Battery SoH</div>
            <div class="metric-value">{st.session_state.last_soh:.1f}%</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("Battery Health")

        fig = go.Figure(
            go.Indicator(
                mode="gauge+number",
                value=st.session_state.last_soh,
                number={
                    "suffix": "%",
                    "font": {"color": ACCENT}
                },
                title={
                    "text": "State of Health",
                    "font": {"color": TEXT}
                },
                gauge={
                    "axis": {
                        "range": [0, 100]
                    },
                    "bar": {
                        "color": ACCENT
                    },
                    "steps": [
                        {
                            "range": [0, 60],
                            "color": "#ef4444"
                        },
                        {
                            "range": [60, 80],
                            "color": "#f59e0b"
                        },
                        {
                            "range": [80, 100],
                            "color": "#10b981"
                        }
                    ]
                }
            )
        )

        apply_chart_theme(fig, 300)

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    with col2:

        st.subheader("Battery Parameter Analysis")

        data = pd.DataFrame({
            "Parameter": [
                "Voltage",
                "Current",
                "Temperature",
                "Resistance"
            ],
            "Value": [
                3.7,
                1.2,
                30,
                35
            ]
        })

        fig = px.bar(
            data,
            x="Parameter",
            y="Value",
            color="Parameter",
            title="Battery Sensor Parameters"
        )

        apply_chart_theme(fig)

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    st.markdown("---")

    st.subheader("Recent Battery Sensor Activity")

    if st.session_state.history:

        df = pd.DataFrame(st.session_state.history)

        st.dataframe(
            df.tail(10),
            use_container_width=True
        )

    else:

        st.info(
            "No sensor history available. "
            "Visit Battery Monitoring to enter readings."
        )


# ============================================================
# 2. BATTERY MONITORING
# ============================================================

elif page == "Battery Monitoring":

    st.subheader("🔋 Battery Parameter Monitoring")

    st.write(
        "Enter battery readings from your IoT sensors."
    )

    col1, col2 = st.columns(2)

    with col1:

        voltage = st.number_input(
            "Voltage (V)",
            min_value=0.0,
            max_value=100.0,
            value=3.7
        )

        current = st.number_input(
            "Current (A)",
            min_value=0.0,
            max_value=100.0,
            value=1.2
        )

    with col2:

        temperature = st.number_input(
            "Temperature (°C)",
            min_value=-50.0,
            max_value=150.0,
            value=30.0
        )

        resistance = st.number_input(
            "Internal Resistance (mΩ)",
            min_value=0.0,
            max_value=500.0,
            value=35.0
        )

    if st.button("SAVE SENSOR READINGS"):

        st.session_state.history.append({

            "Time": datetime.now().strftime(
                "%d-%m-%Y %H:%M:%S"
            ),

            "Voltage": voltage,

            "Current": current,

            "Temperature": temperature,

            "Resistance": resistance

        })

        st.success(
            "Battery readings saved successfully!"
        )

    st.markdown("---")

    st.subheader("Current Sensor Status")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Voltage", f"{voltage} V")

    c2.metric("Current", f"{current} A")

    c3.metric("Temperature", f"{temperature} °C")

    c4.metric("Resistance", f"{resistance} mΩ")

    if st.session_state.history:

        st.subheader("Sensor History")

        df = pd.DataFrame(
            st.session_state.history
        )

        st.dataframe(
            df,
            use_container_width=True
        )

        st.download_button(
            "📥 Download Sensor Data",
            df.to_csv(index=False),
            file_name="battery_sensor_data.csv",
            mime="text/csv"
        )

        fig = px.line(
            df,
            x="Time",
            y=["Voltage", "Current", "Temperature"],
            markers=True,
            title="Battery Sensor History"
        )

        apply_chart_theme(fig)

        st.plotly_chart(
            fig,
            use_container_width=True
        )


# ============================================================
# 3. AI HEALTH PREDICTION
# ============================================================

elif page == "AI Health Prediction":

    st.subheader("🤖 Battery State of Health Prediction")

    st.write(
        "Estimate battery health using capacity, "
        "internal resistance and cycle count."
    )

    col1, col2 = st.columns(2)

    with col1:

        capacity = st.number_input(
            "Present Battery Capacity (Ah)",
            1.0,
            500.0,
            42.0
        )

        nominal = st.number_input(
            "Original Battery Capacity (Ah)",
            1.0,
            500.0,
            50.0
        )

    with col2:

        resistance = st.number_input(
            "Internal Resistance (mΩ)",
            0.0,
            500.0,
            35.0
        )

        cycles = st.number_input(
            "Battery Cycle Count",
            0,
            10000,
            420
        )

    if st.button("🤖 PREDICT BATTERY HEALTH"):

        soh = calculate_soh(
            capacity,
            nominal,
            resistance,
            cycles
        )

        st.session_state.last_soh = soh

        st.markdown("---")

        st.subheader("Prediction Results")

        st.metric(
            "Estimated Battery SoH",
            f"{soh:.2f}%"
        )

        st.progress(
            int(soh)
        )

        if soh >= 80:

            st.success(
                "GOOD HEALTH: Potentially suitable for "
                "continued EV use, subject to professional testing."
            )

        elif soh >= 60:

            st.warning(
                "SECOND-LIFE CANDIDATE: Further safety testing "
                "is required before stationary storage."
            )

        else:

            st.error(
                "POOR HEALTH: Not recommended for reuse. "
                "Professional inspection is required."
            )

        fig = go.Figure(
            go.Indicator(
                mode="gauge+number",
                value=soh,
                number={
                    "suffix": "%",
                    "font": {"color": ACCENT}
                },
                title={
                    "text": "Battery State of Health",
                    "font": {"color": TEXT}
                },
                gauge={
                    "axis": {"range": [0, 100]},
                    "bar": {"color": ACCENT}
                }
            )
        )

        apply_chart_theme(fig, 300)

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        st.caption(
            "Prototype heuristic estimate, not a trained "
            "Machine Learning prediction model."
        )


# ============================================================
# 4. ANOMALY DETECTION
# ============================================================

elif page == "Anomaly Detection":

    st.subheader(
        "🚨 Battery Abnormal Behaviour Detection"
    )

    st.write(
        "Enter sensor values to identify abnormal battery conditions."
    )

    col1, col2 = st.columns(2)

    with col1:

        voltage = st.number_input(
            "Battery Voltage (V)",
            0.0,
            100.0,
            3.7
        )

        temperature = st.number_input(
            "Battery Temperature (°C)",
            -50.0,
            150.0,
            30.0
        )

    with col2:

        current = st.number_input(
            "Battery Current (A)",
            0.0,
            100.0,
            1.2
        )

        resistance = st.number_input(
            "Internal Resistance (mΩ)",
            0.0,
            500.0,
            35.0
        )

    if st.button("🚨 DETECT ABNORMAL CONDITIONS"):

        alerts = []

        if temperature > 45:

            alerts.append(
                "High battery temperature detected."
            )

        if voltage < 2.5 or voltage > 4.25:

            alerts.append(
                "Voltage outside configured demo limits."
            )

        if current > 2:

            alerts.append(
                "High discharge current detected."
            )

        if resistance > 80:

            alerts.append(
                "High internal resistance detected."
            )

        if alerts:

            st.error(
                "⚠️ ABNORMAL CONDITIONS DETECTED"
            )

            for alert in alerts:

                st.write("🚨", alert)

        else:

            st.success(
                "No abnormal conditions detected "
                "by the configured demo rules."
            )

        st.markdown("---")

        st.subheader("Sensor Analysis")

        df = pd.DataFrame({

            "Parameter": [
                "Voltage",
                "Current",
                "Temperature",
                "Resistance"
            ],

            "Reading": [
                voltage,
                current,
                temperature,
                resistance
            ]

        })

        fig = px.bar(
            df,
            x="Parameter",
            y="Reading",
            color="Parameter",
            title="Abnormal Behaviour Analysis"
        )

        apply_chart_theme(fig)

        st.plotly_chart(
            fig,
            use_container_width=True
        )


# ============================================================
# 5. SECOND-LIFE EVALUATION
# ============================================================

elif page == "Second-Life Evaluation":

    st.subheader(
        "♻️ Second-Life Battery Suitability"
    )

    st.write(
        "Evaluate whether a retired EV battery may "
        "be considered for stationary solar storage."
    )

    soh = st.slider(
        "Battery State of Health (%)",
        0,
        100,
        75
    )

    temperature = st.number_input(
        "Operating Temperature (°C)",
        -50.0,
        150.0,
        30.0
    )

    resistance = st.number_input(
        "Internal Resistance (mΩ)",
        0.0,
        500.0,
        40.0
    )

    if st.button(
        "♻️ EVALUATE SECOND-LIFE POTENTIAL"
    ):

        st.markdown("---")

        if (
            soh >= 60
            and temperature <= 45
            and resistance <= 100
        ):

            st.success(
                "POTENTIAL SECOND-LIFE CANDIDATE"
            )

            st.write(
                "The battery may be considered for stationary "
                "solar energy storage after professional "
                "electrical, thermal and safety validation."
            )

        else:

            st.error(
                "NOT RECOMMENDED FOR SECOND-LIFE DEPLOYMENT"
            )

            st.write(
                "The battery requires expert inspection "
                "and appropriate recycling assessment."
            )

    st.info(
        "A numerical SoH threshold alone cannot establish battery safety."
    )


# ============================================================
# 6. SOLAR ENERGY PLANNER
# ============================================================

elif page == "Solar Energy Planner":

    st.subheader(
        "☀️ Smart Solar Energy Recovery System"
    )

    st.write(
        "Estimate solar generation and battery backup capacity."
    )

    col1, col2 = st.columns(2)

    with col1:

        battery = st.number_input(
            "Battery Energy (kWh)",
            0.1,
            1000.0,
            5.0
        )

        daily_load = st.number_input(
            "Daily Energy Requirement (kWh)",
            0.1,
            1000.0,
            2.0
        )

    with col2:

        sunlight = st.number_input(
            "Peak Sunlight Hours",
            0.1,
            15.0,
            5.0
        )

        panel = st.number_input(
            "Solar Panel Rating (W)",
            50,
            1000,
            450
        )

    if st.button(
        "☀️ CALCULATE SOLAR REQUIREMENTS"
    ):

        usable_energy = battery * 0.8

        backup_days = (
            usable_energy / daily_load
        )

        required_kw = (
            daily_load / (sunlight * 0.75)
        )

        panel_count = int(
            np.ceil(
                required_kw * 1000 / panel
            )
        )

        solar_generation = (
            panel_count * panel / 1000
        ) * sunlight * 0.75

        st.markdown("---")

        st.subheader("Solar Energy Results")

        c1, c2, c3 = st.columns(3)

        c1.metric(
            "Usable Battery Energy",
            f"{usable_energy:.2f} kWh"
        )

        c2.metric(
            "Backup Duration",
            f"{backup_days:.2f} Days"
        )

        c3.metric(
            "Solar Panels Required",
            str(panel_count)
        )

        st.markdown("---")

        st.subheader(
            "Solar Energy Generation Analysis"
        )

        chart_data = pd.DataFrame({

            "Energy": [
                daily_load,
                solar_generation
            ],

            "Category": [
                "Daily Energy Requirement",
                "Estimated Solar Generation"
            ]

        })

        fig = px.bar(
            chart_data,
            x="Category",
            y="Energy",
            color="Category",
            title="Daily Energy Comparison"
        )

        apply_chart_theme(fig)

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        st.success(
            f"Estimated Solar Generation: "
            f"{solar_generation:.2f} kWh/day"
        )

        st.caption(
            "Indicative calculation using 80% usable battery "
            "energy and 75% solar system performance."
        )


# ============================================================
# 7. PROJECT INFORMATION
# ============================================================

elif page == "Project Information":

    st.subheader(
        "📘 About Our Project"
    )

    st.markdown("""
    ## AI-Powered Second-Life EV Battery Intelligence
    ## & Smart Energy Recovery System

    **Domain:** E-Battery & Environmental Sustainability

    ---

    ### Problem Statement

    Conventional Electric Vehicle Battery Management Systems
    mainly monitor voltage, current and temperature but lack
    predictive analysis of battery health and degradation.

    They are unable to efficiently identify abnormal battery
    conditions and assess the reuse potential of retired batteries.

    As a result, reusable batteries may be discarded unnecessarily,
    while unsuitable batteries may be reused without proper
    safety evaluation.

    ### Proposed Solution

    Our proposed system integrates Artificial Intelligence,
    IoT sensors and Machine Learning to continuously monitor
    battery conditions, predict State of Health (SoH), and
    detect abnormal behaviour.

    It also evaluates battery suitability for second-life
    applications through a smart solar energy storage prototype.

    ---

    ### Technologies Used

    - Python
    - Artificial Intelligence
    - Internet of Things (IoT)
    - Machine Learning
    - ESP32 Microcontroller
    - Battery Sensors
    - Solar Energy Storage
    - Data Visualization

    ---

    ### Main Objectives

    1. Monitor battery parameters continuously.
    2. Predict battery State of Health.
    3. Detect abnormal battery behaviour.
    4. Identify second-life battery potential.
    5. Support smart solar energy storage.
    6. Reduce electronic waste.

    ---

    ### Expected Environmental Impact

    ♻️ Reduced electronic waste

    🔋 Improved battery utilization

    ☀️ Renewable energy recovery

    🌍 Environmental sustainability

    💚 Promotion of circular energy systems
    """)

    st.success(
        "Building a sustainable future through "
        "intelligent battery reuse."
    )


# ============================================================
# FOOTER
# ============================================================

st.markdown("---")

st.markdown(
    f"""
    <div style="
        text-align:center;
        padding:20px;
        color:{ACCENT};
    ">

        <h4 style="color:{ACCENT};">
        AI + IoT + MACHINE LEARNING
        </h4>

        <p style="color:{SECONDARY};">
        SECOND-LIFE EV BATTERY INTELLIGENCE SYSTEM
        </p>

        <p style="color:{SECONDARY};">
        Academic Project Prototype | 2026
        </p>

    </div>
    """,
    unsafe_allow_html=True
)