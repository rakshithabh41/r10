import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime

# --- 1. PAGE SETUP ---
st.set_page_config(page_title="iDEX Command Intelligence", page_icon="🛡️", layout="wide")

# --- 2. PREMIUM LIGHT MODE CSS ---
st.markdown("""
    <style>
    /* Clean Light Theme */
    .stApp { background-color: #FFFFFF; color: #1E293B; }

    /* Elegant Header Branding */
    .header-box {
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding: 20px;
        background: #F8FAFC;
        border-radius: 15px;
        margin-bottom: 20px;
        border: 1px solid #E2E8F0;
    }

    /* High-End Banner Styling */
    .banner-img {
        width: 100%;
        border-radius: 15px;
        margin-bottom: 25px;
        box-shadow: 0 4px 15px rgba(0,0,0,0.1);
    }

    /* Card Styling */
    div[data-testid="column"] {
        background: white;
        border-radius: 15px;
        padding: 22px;
        border: 1px solid #E2E8F0;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05);
    }

    /* Metric Typography */
    [data-testid="stMetricValue"] { color: #1E40AF !important; font-weight: 800; font-size: 36px; }
    [data-testid="stMetricLabel"] { color: #64748B !important; font-size: 14px; font-weight: 600; }

    h1, h2, h3 { color: #0F172A; font-family: 'Inter', sans-serif; }
    </style>
    """, unsafe_allow_html=True)

# --- 3. BRANDING HEADER (Requested Logos) ---
st.markdown(f"""
    <div class="header-box">
        <img src="https://images.seeklogo.com/logo-png/25/3/government-of-india-logo-png_seeklogo-254007.png" height="75">
        <div style="text-align: center;">
            <h2 style="margin:0; letter-spacing:-1px;">STRATEGIC COMMAND DASHBOARD</h2>
            <p style="margin:0; color: #1E40AF; font-weight:bold;">iDEX | Ministry of Defence | 2026 Strategic Briefing</p>
        </div>
        <div style="display: flex; gap: 15px;">
            <img src="https://th.bing.com/th/id/OIP.3GcWaN1zlyuJaXCw6L0LjAHaHa?w=193&h=193&c=7&r=0&o=7&pid=1.7&rm=3" height="65">
            <img src="https://tse3.mm.bing.net/th/id/OIP.7axsnoBlBRuvmLizw8OhTgHaB5?rs=1&pid=ImgDetMain&o=7&rm=3" height="65">
        </div>
    </div>
""", unsafe_allow_html=True)

# --- 4. TOP BANNER IMAGE ---
st.markdown('<img src="https://idex.gov.in/uploads/banner/1759916267_67beb4b78c1471c60842.jpg" class="banner-img">',
            unsafe_allow_html=True)

# --- 5. 2026 DATA ENGINE ---
stats = {
    "winners": "650+",
    "contracts": "430+",
    "budget": "₹7.85 L Cr",
    "aditi": "30 Projects",
    "value": "₹3,450 Cr"
}

# Historical Trend Data
trend_df = pd.DataFrame({
    'Period': ['FY22', 'FY23', 'FY24', 'FY25', 'FY26 (Proj)'],
    'Contracts': [102, 180, 260, 430, 520],
    'Induction Val': [280, 800, 1900, 3000, 3450]
})

# --- 6. EXECUTIVE KPI ROW ---
m1, m2, m3, m4 = st.columns(4)
m1.metric("iDEX WINNERS", stats["winners"], "↑ 22% FY25")
m2.metric("SIGNED CONTRACTS", stats["contracts"], "Active Milestones")
m3.metric("ADITI 2.0 PORTFOLIO", stats["aditi"], "Deep-Tech Grants")
m4.metric("TOTAL DEF BUDGET", stats["budget"], "FY 2026-27")

st.write("##")

# --- 7. ANALYTICS & INSIGHTS ---
col_graph, col_dist = st.columns([1.8, 1])

with col_graph:
    st.subheader("📈 Scale of Indigenization (Contracts vs. Value)")
    fig = go.Figure()
    fig.add_trace(
        go.Bar(x=trend_df['Period'], y=trend_df['Induction Val'], name="Value (₹ Cr)", marker_color='#DBEAFE'))
    fig.add_trace(go.Scatter(x=trend_df['Period'], y=trend_df['Contracts'], name="Contracts", yaxis="y2",
                             line=dict(color='#1E40AF', width=4)))

    fig.update_layout(
        yaxis2=dict(overlaying='y', side='right', title="Contract Count"),
        yaxis=dict(title="Value (₹ Crore)"),
        paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)',
        legend=dict(orientation="h", y=1.1, x=0.5, xanchor="center"),
        margin=dict(l=0, r=0, t=30, b=0)
    )
    st.plotly_chart(fig, use_container_width=True)

with col_dist:
    st.subheader("🎯 Tech Sector Distribution")
    pie_data = pd.DataFrame({
        "Sector": ["AI & Cyber", "Unmanned Sys", "Space Tech", "Quantum", "Others"],
        "Weight": [35, 25, 15, 15, 10]
    })
    fig_pie = px.pie(pie_data, values='Weight', names='Sector', hole=0.6,
                     color_discrete_sequence=px.colors.sequential.Blues_r)
    fig_pie.update_layout(showlegend=False, margin=dict(t=0, b=0, l=0, r=0))
    st.plotly_chart(fig_pie, use_container_width=True)

# --- 8. STRATEGIC MISSION TRACKER ---
st.write("##")
inf_l, inf_r = st.columns([1, 1.3])

with inf_l:
    st.markdown("### 🏛️ iDEX Strategic Briefing")
    st.success(f"""
    **ADITI 2.0 Impact:**
    - Allocated **₹750 Crore** for 2024–2026 high-end research.
    - Grants increased to **₹25 Crore** for high-risk deep-tech.
    """)
    st.info("""
    **Atmanirbhar Milestone:**
    - India's annual defence production has crossed **₹1.5 Lakh Cr**.
    - Target for 2029: **₹3 Lakh Cr** with iDEX startups as key OEMs.
    """)

with inf_r:
    st.markdown("### 🚀 Critical TRL-9 Missions")
    mission_df = pd.DataFrame([
        {"Project": "Quantum Key Dist.", "Agency": "Army", "Status": "In Procurement", "Impact": "Critical"},
        {"Project": "Autonomous Swarm", "Agency": "Navy", "Status": "Field Induction", "Impact": "High"},
        {"Project": "Satellite Nano-Thrusters", "Agency": "Space", "Status": "Orbit Validated", "Impact": "Strategic"},
        {"Project": "AI Surveillance", "Agency": "Air Force", "Status": "User Trials Done", "Impact": "High"}
    ])
    st.table(mission_df)

# --- 9. FOOTER ---
st.divider()
st.markdown(
    f"<center><small>Last Update: {datetime.now().strftime('%d %b %Y')} | Data Source: PIB & Department of Defence Production | FY2026-27 Intelligence Sync</small></center>",
    unsafe_allow_html=True)