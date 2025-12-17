import streamlit as st
import pandas as pd
import time
import plotly.express as px
import plotly.graph_objects as go
import random

# -----------------------------------------------------------------------------
# 1. PAGE CONFIGURATION
# -----------------------------------------------------------------------------
st.set_page_config(
    page_title="PharmaGenic AI | Command Center",
    page_icon="🧬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -----------------------------------------------------------------------------
# 2. STRONG CSS (HOVER EFFECTS & GLOW)
# -----------------------------------------------------------------------------
st.markdown("""
<style>
    /* 1. Main Background */
    .stApp {
        background-color: #0b0f19;
        color: white;
    }

    /* 2. METRICS CARDS (Blue Glow on Hover) */
    div[data-testid="metric-container"] {
        background-color: #1e293b !important;
        border: 2px solid #334155 !important;
        border-radius: 12px;
        padding: 20px;
        transition: all 0.3s ease-in-out;
    }
    div[data-testid="metric-container"]:hover {
        background-color: #111827 !important;
        border-color: #00e396 !important; /* Neon Green Border */
        transform: translateY(-5px) scale(1.02) !important;
        box-shadow: 0 0 25px rgba(0, 227, 150, 0.4) !important;
        cursor: pointer;
    }
    
    /* Text Inside Metrics */
    div[data-testid="stMetricValue"] {
        color: #ffffff !important;
        font-size: 28px !important;
        font-weight: 800 !important;
        text-shadow: 0 0 10px rgba(255, 255, 255, 0.2);
    }
    div[data-testid="stMetricLabel"] {
        color: #94a3b8 !important;
        font-size: 14px !important;
    }
    div[data-testid="stMetricDelta"] { color: #00e396 !important; }

    /* 3. AGENT STATUS CARDS (Hover Slide Effect) */
    .agent-card {
        background-color: #1e293b;
        padding: 12px;
        border-radius: 6px;
        border-left: 3px solid #334155;
        text-align: left;
        font-size: 14px;
        color: #cbd5e1;
        margin-bottom: 10px;
        transition: all 0.3s ease;
    }
    .agent-card:hover {
        background-color: #0f172a;
        border-left: 3px solid #38bdf8; /* Cyan Border */
        padding-left: 20px; /* Slide Right */
        box-shadow: 0 0 15px rgba(56, 189, 248, 0.3);
        color: white;
        cursor: default;
    }

    /* 4. ALERTS (Hover Zoom) */
    div[data-testid="stAlert"] {
        transition: all 0.3s ease;
    }
    div[data-testid="stAlert"]:hover {
        transform: scale(1.02);
        box-shadow: 0 4px 15px rgba(0,0,0,0.5);
    }

    /* 5. Input Field & Buttons */
    .stTextInput > div > div > input {
        color: white;
        background-color: #1e293b;
        border: 1px solid #475569;
        border-radius: 8px;
        padding: 10px;
    }
    div.stButton > button {
        background: linear-gradient(90deg, #2563eb, #3b82f6);
        color: white;
        border: none;
        padding: 12px 24px;
        font-weight: bold;
        text-transform: uppercase;
        border-radius: 8px;
        width: 100%;
        box-shadow: 0 0 15px rgba(37, 99, 235, 0.6);
        transition: all 0.3s;
    }
    div.stButton > button:hover {
        transform: scale(1.02);
        box-shadow: 0 0 25px rgba(37, 99, 235, 0.9);
    }

    /* 6. Headers */
    .header-style {
        font-size: 22px;
        font-weight: 700;
        color: #f8fafc;
        border-bottom: 2px solid #334155;
        padding-bottom: 10px;
        margin-bottom: 20px;
        margin-top: 20px;
    }
    
    .active-dot {
        height: 10px;
        width: 10px;
        background-color: #10b981;
        border-radius: 50%;
        display: inline-block;
        margin-right: 10px;
        box-shadow: 0 0 5px #10b981;
    }
</style>
""", unsafe_allow_html=True)

# -----------------------------------------------------------------------------
# 3. SIDEBAR
# -----------------------------------------------------------------------------
with st.sidebar:
    st.title("🧬 PharmaGenic")
    st.caption("ORCHESTRATION CONSOLE v4.2")
    st.markdown("---")
    
    st.subheader("🛠 System Config")
    st.selectbox("Model Architecture", ["GPT-4o (Reasoning Core)", "Claude 3.5 Sonnet", "Llama-3-70B-Instruct"])
    st.slider("Max Search Depth", 1, 20, 15)
    st.slider("Confidence Threshold", 0.0, 1.0, 0.85)
    
    st.markdown("---")
    st.subheader("📡 Data Streams")
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("✅ **IQVIA**")
        st.markdown("✅ **USPTO**")
    with col2:
        st.markdown("✅ **PubMed**")
        st.markdown("✅ **Internal**")
        
    st.markdown("---")
    st.info("⚡ GPU Cluster: **Active**")
    st.success("🔒 Security: **Encrypted**")

# -----------------------------------------------------------------------------
# 4. MAIN LAYOUT
# -----------------------------------------------------------------------------

c1, c2 = st.columns([3, 1])
with c1:
    st.markdown("# 🚀 Mission Control Center")
    st.markdown("Autonomous Agentic Orchestration for Pharmaceutical R&D")
with c2:
    st.metric(label="System Uptime", value="99.9%", delta="Stable")

st.markdown("---")

# -----------------------------------------------------------------------------
# 5. PRE-SEARCH DASHBOARD (HOME PAGE)
# -----------------------------------------------------------------------------
if 'analyzed' not in st.session_state:
    st.session_state.analyzed = False

st.markdown('<div class="header-style">1. Initiate Research Task</div>', unsafe_allow_html=True)

col_input, col_btn = st.columns([4, 1])
with col_input:
    molecule = st.text_input("Target Molecule / Indication", placeholder="Enter INN Name (e.g. Metformin, Atorvastatin)...", label_visibility="collapsed")
with col_btn:
    btn = st.button("🚀 INITIALIZE AGENT SWARM")

# Live Monitor (Visible ONLY before search)
if not btn and not st.session_state.analyzed:
    st.markdown('<div class="header-style">2. Live System Activity</div>', unsafe_allow_html=True)
    
    g1, g2, g3 = st.columns(3)
    
    with g1:
        st.markdown("**📡 Agent Swarm Status**")
        # Hover Effect applied via 'agent-card' class
        st.markdown("""
        <div class="agent-card"><span class="active-dot"></span>Master Agent: <b>IDLE</b></div>
        <div class="agent-card"><span class="active-dot"></span>IQVIA Insights Agent: <b>IDLE</b></div>
        <div class="agent-card"><span class="active-dot"></span>Patent Landscape Agent: <b>IDLE</b></div>
        <div class="agent-card"><span class="active-dot"></span>Clinical Trials Agent: <b>IDLE</b></div>
        """, unsafe_allow_html=True)
        
    with g2:
        st.markdown("**⚡ Recent System Alerts**")
        # UPDATED DATE TO DEC 2025
        st.info("ℹ️ IQVIA Database updated: Dec 2025 (Q4)")
        st.warning("⚠️ Patent Database: Sync scheduled at 02:00 AM")
        
    with g3:
        st.markdown("**📊 Global API Latency**")
        df_latency = pd.DataFrame({'Region': ['US', 'EU', 'APAC'], 'ms': [120, 145, 90]})
        fig_mini = px.bar(df_latency, x='Region', y='ms', height=180)
        fig_mini.update_layout(
            margin=dict(l=0,r=0,t=0,b=0), 
            paper_bgcolor='rgba(0,0,0,0)', 
            plot_bgcolor='rgba(0,0,0,0)', 
            font_color='#cbd5e1'
        )
        fig_mini.update_traces(marker_color='#3b82f6')
        st.plotly_chart(fig_mini, use_container_width=True)

# -----------------------------------------------------------------------------
# 6. EXECUTION LOGIC (POST-CLICK)
# -----------------------------------------------------------------------------
if btn and molecule:
    st.session_state.analyzed = True
    
    st.write("")
    st.markdown('<div class="header-style">3. Agentic Workflow Execution</div>', unsafe_allow_html=True)
    
    # STATUS LOGS
    with st.status("⚡ **Orchestrating Agent Swarm...**", expanded=True) as status:
        st.write(f"target_molecule: **{molecule}**")
        time.sleep(1)
        st.write("├── 🧠 **Master Agent:** Decomposing user strategy...")
        time.sleep(0.5)
        st.write("├── 📊 **IQVIA Insights Agent:** Fetching market sales & volume...")
        time.sleep(0.5)
        st.write("├── ⚖️ **Patent Landscape Agent:** Checking FTO & Expiry...")
        time.sleep(0.5)
        st.write("└── 🔬 **Clinical Trials Agent:** Identifying failed trials...")
        time.sleep(0.5)
        status.update(label="✅ **Mission Complete: Report Generated**", state="complete", expanded=False)

    st.divider()
    
    # -----------------------------------------------------------------------------
    # 7. RESULTS DASHBOARD
    # -----------------------------------------------------------------------------
    st.markdown(f"### 📄 Intelligence Dossier: {molecule}")
    
    # METRICS (With Glow Effect)
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("TAM (Total Addressable Market)", "$4.2 Bn", "+12%")
    m2.metric("Feasibility Index", "92/100", "High")
    m3.metric("Competitive Density", "Low", "2 Players")
    m4.metric("Patent Expiry", "2026", "Clear FTO")
    
    st.write("")
    
    tab1, tab2, tab3 = st.tabs(["💰 Market Projection", "⚖️ Patent Landscape", "🤖 AI Verdict"])
    
    with tab1:
        # Revenue Chart
        df = pd.DataFrame({
            "Year": [2026, 2027, 2028, 2029, 2030],
            "Revenue ($M)": [50, 150, 400, 850, 1600],
            "Scenario": ["Base", "Base", "Base", "Base", "Optimistic"]
        })
        fig = px.area(df, x="Year", y="Revenue ($M)", title="Projected Revenue Stream")
        fig.update_layout(
            plot_bgcolor="rgba(0,0,0,0)", 
            paper_bgcolor="rgba(0,0,0,0)", 
            font_color="white",
            yaxis=dict(gridcolor='rgba(255,255,255,0.1)'),
            xaxis=dict(gridcolor='rgba(255,255,255,0.1)')
        )
        fig.update_traces(line_color='#38bdf8', fillcolor='rgba(56, 189, 248, 0.3)')
        st.plotly_chart(fig, use_container_width=True)
        
    with tab2:
        st.markdown("##### Global Patent Status")
        # Neon Pie Chart
        labels = ['Expired (Safe)', 'Active (Blocked)', 'Licensable']
        values = [65, 20, 15]
        colors = ['#00e396', '#ff4560', '#feb019'] 
        
        fig2 = go.Figure(data=[go.Pie(labels=labels, values=values, hole=.5)])
        fig2.update_traces(marker=dict(colors=colors)) 
        fig2.update_layout(
            plot_bgcolor="rgba(0,0,0,0)", 
            paper_bgcolor="rgba(0,0,0,0)", 
            font_color="white",
            showlegend=True,
            legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
        )
        st.plotly_chart(fig2, use_container_width=True)
        
    with tab3:
        st.success(f"""
        ### 🎯 Recommendation: PROCEED
        
        **Analysis:** The **Master Agent** has correlated **expired patents** with **high unmet clinical needs** in Adjuvant Therapy.
        
        * **Strategy:** Utilize 505(b)(2) regulatory pathway.
        * **Next Action:** Generate IND filing draft.
        """)
        
        c_btn1, c_btn2 = st.columns([1, 4])
        with c_btn1:
            st.download_button("📥 Download Report", data="PDF", file_name=f"{molecule}_Dossier.pdf")

# -----------------------------------------------------------------------------
# 8. FOOTER (Professional Copyright)
# -----------------------------------------------------------------------------
st.write("")
st.write("")
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #64748b; font-size: 13px; font-family: sans-serif;">
    © 2025 PharmaGenic AI Systems Inc. &nbsp; • &nbsp; 
    Built for <b>EY Techathon 6.0</b> &nbsp; • &nbsp; 
    <span style="color: #3b82f6;">Confidential & Proprietary</span>
</div>
""", unsafe_allow_html=True)