

import streamlit as st
from detection import detect_fault
from ai_assistant import explain_fault

# PAGE SETTINGS
st.set_page_config(
    page_title="Smart Transformer AI Dashboard",
    page_icon="⚡",
    layout="wide"
)

# CUSTOM CSS
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: linear-gradient(135deg, #071426, #10243d);
    color: #f1f5f9;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1250px;
}

h1 {
    color: #ffffff !important;
    font-size: 36px !important;
    font-weight: 800 !important;
}

h2, h3 {
    color: #e2e8f0 !important;
    font-weight: 700 !important;
}

p, label {
    color: #cbd5e1 !important;
}

[data-testid="stMetric"] {
    background: #142b46;
    border: 1px solid #285071;
    padding: 22px;
    border-radius: 15px;
}

[data-testid="stMetricValue"] {
    color: #38bdf8 !important;
    font-size: 30px !important;
    font-weight: 800 !important;
}

.stButton > button {
    background: linear-gradient(90deg, #0284c7, #06b6d4);
    color: white;
    border: none;
    border-radius: 10px;
    padding: 12px 25px;
    font-size: 16px;
    font-weight: 700;
    width: 100%;
    transition: 0.3s;
}

.stButton > button:hover {
    background: linear-gradient(90deg, #0369a1, #0891b2);
    transform: translateY(-2px);
}

.stSlider [data-baseweb="slider"] {
    margin-top: 10px;
}

div[data-testid="stAlert"] {
    border-radius: 12px;
}

.section-card {
    background: #142b46;
    border: 1px solid #285071;
    border-radius: 16px;
    padding: 22px;
    margin-bottom: 12px;
}

.status-normal {
    color: #4ade80;
    font-weight: 800;
}

.status-warning {
    color: #fb923c;
    font-weight: 800;
}

.ai-card {
    background: #132d48;
    border-left: 5px solid #22d3ee;
    border-radius: 12px;
    padding: 22px;
}

.footer {
    text-align: center;
    color: #94a3b8;
    font-size: 12px;
    padding-top: 25px;
}
</style>
""", unsafe_allow_html=True)


# HEADER
st.markdown("""
<h1>⚡ SMART TRANSFORMER</h1>
<p style="font-size:17px;color:#38bdf8 !important;">
Intelligent Monitoring & Automatic Recovery System
</p>
""", unsafe_allow_html=True)

st.divider()


# TRANSFORMER MONITORING
st.header("🔌 Transformer Monitoring")

load1 = st.slider("Transformer 1 Load (kVA)", 0, 100, 95)
load2 = st.slider("Transformer 2 Load (kVA)", 0, 100, 40)

col1, col2 = st.columns(2)

with col1:
    st.markdown('<div class="section-card">', unsafe_allow_html=True)
    st.subheader("Transformer 01")
    st.metric("Current Load", f"{load1} kVA")
    st.progress(load1 / 100)

    if load1 > 80:
        st.markdown('<p class="status-warning">⚠ OVERLOAD WARNING</p>', unsafe_allow_html=True)
    else:
        st.markdown('<p class="status-normal">● NORMAL OPERATION</p>', unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)

with col2:
    st.markdown('<div class="section-card">', unsafe_allow_html=True)
    st.subheader("Transformer 02")
    st.metric("Current Load", f"{load2} kVA")
    st.progress(load2 / 100)

    if load2 > 80:
        st.markdown('<p class="status-warning">⚠ OVERLOAD WARNING</p>', unsafe_allow_html=True)
    else:
        st.markdown('<p class="status-normal">● NORMAL OPERATION</p>', unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)


# AUTOMATIC RECOVERY
st.divider()
st.header("🔄 Automatic Recovery")

st.markdown("""
<p style="color:#94a3b8 !important;">
Simulated load redistribution from an overloaded transformer
to another transformer with available capacity.
</p>
""", unsafe_allow_html=True)

if st.button("⚡ RUN AUTOMATIC RECOVERY"):

    if load1 <= 80:
        st.success("No recovery needed. Transformer 1 is within demo limits.")

    else:
        transfer = min(load1 - 80, 100 - load2)

        if transfer <= 0:
            st.error("Recovery not possible. Transformer 2 has no spare capacity.")

        else:
            new_load1 = load1 - transfer
            new_load2 = load2 + transfer

            st.success("✅ SIMULATED LOAD TRANSFER COMPLETED!")

            r1, r2, r3 = st.columns(3)

            r1.metric("Transferred", f"{transfer} kVA")
            r2.metric("Transformer 1", f"{new_load1} kVA")
            r3.metric("Transformer 2", f"{new_load2} kVA")


# FAULT DETECTION
st.divider()
st.header("🧠 Intelligent Fault Detection")

st.markdown("""
<p style="color:#94a3b8 !important;">
Adjust the simulated electrical readings to identify possible faults.
</p>
""", unsafe_allow_html=True)

c1, c2, c3 = st.columns(3)

with c1:
    voltage = st.slider("Voltage (V)", 150, 250, 230)

with c2:
    current = st.slider("Current (A)", 0, 150, 80)

with c3:
    temperature = st.slider("Temperature (°C)", 20, 120, 40)

fault = detect_fault(voltage, current, temperature, load1)

st.subheader("Detection Result")

if fault == "NORMAL":
    st.success("✅ NO FAULT DETECTED — NORMAL CONDITION")
else:
    st.error(f"⚠ FAULT DETECTED: {fault}")


# GEMINI AI EXPLANATION
st.divider()
st.header("✨ Gemini AI Analysis")

if fault == "NORMAL":
    st.info("Gemini AI explanation will appear when a fault is detected.")

else:
    with st.spinner("Gemini AI is analysing the simulated readings..."):
        explanation = explain_fault(
            fault,
            voltage,
            current,
            temperature,
            load1
        )

    st.markdown('<div class="ai-card">', unsafe_allow_html=True)
    st.markdown(explanation)
    st.markdown('</div>', unsafe_allow_html=True)


# FOOTER
st.markdown("""
<div class="footer">
SMART TRANSFORMER MONITORING & RECOVERY SIMULATOR<br>
Educational Software Prototype | AI-Assisted Fault Explanation
</div>
""", unsafe_allow_html=True)

st.caption(
    "Note: Demo thresholds and readings are illustrative only. "
    "This software does not monitor or control real electrical equipment."
)
