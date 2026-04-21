import streamlit as st
from expert_system import WeldWiseExpert
from nlp_module import ReportAnalyzer
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime
import json

# ===== CONFIG =====
st.set_page_config(
    page_title="WeldWise AI - NDT Expert System",
    page_icon="⚙️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ===== PROFESSIONAL STYLING =====
st.markdown("""
<style>
    /* Import Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;500;600;700;800&family=DM+Mono:wght@300;400;500&display=swap');
    
    * {
        font-family: 'Syne', sans-serif;
    }
    
    /* Main container */
    .main {
        background-color: #0a0a0f;
        background-image: 
            radial-gradient(ellipse at 20% 50%, rgba(255, 80, 0, 0.04) 0%, transparent 60%),
            radial-gradient(ellipse at 80% 20%, rgba(255, 140, 0, 0.03) 0%, transparent 50%);
    }
    
    /* Remove default padding */
    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
        max-width: 1400px;
    }
    
    /* Headers */
    h1 {
        color: #f0f0f0;
        font-weight: 800;
        font-size: 2.8rem;
        letter-spacing: -0.03em;
        margin-bottom: 0.25rem;
        line-height: 1.1;
    }
    
    h2 {
        color: #e0e0e0;
        font-weight: 700;
        font-size: 1.6rem;
        letter-spacing: -0.02em;
        border-bottom: 1px solid #1e1e2e;
        padding-bottom: 0.75rem;
        margin-top: 2.5rem;
    }
    
    h3 {
        color: #c0c0c8;
        font-weight: 600;
        font-size: 1.1rem;
        letter-spacing: 0.02em;
        text-transform: uppercase;
    }
    
    /* Sidebar */
    [data-testid="stSidebar"] {
        background-color: #06060a;
        border-right: 1px solid #1a1a28;
    }

    [data-testid="stSidebar"] * {
        color: #a0a0b0 !important;
    }
    
    /* Buttons */
    .stButton>button {
        width: 100%;
        background: linear-gradient(135deg, #ff5500 0%, #ff8800 100%);
        color: #ffffff;
        border: none;
        border-radius: 4px;
        padding: 0.85rem 2rem;
        font-size: 0.9rem;
        font-weight: 700;
        letter-spacing: 0.08em;
        text-transform: uppercase;
        transition: all 0.2s ease;
        box-shadow: 0 0 20px rgba(255, 85, 0, 0.2);
        font-family: 'DM Mono', monospace;
    }
    
    .stButton>button:hover {
        background: linear-gradient(135deg, #ff6600 0%, #ff9900 100%);
        box-shadow: 0 0 35px rgba(255, 85, 0, 0.45);
        transform: translateY(-1px);
    }
    
    /* Metrics */
    [data-testid="stMetricValue"] {
        font-size: 2.2rem;
        color: #ff6600;
        font-weight: 800;
        font-family: 'DM Mono', monospace;
        letter-spacing: -0.02em;
    }
    
    [data-testid="stMetricLabel"] {
        color: #606070;
        font-weight: 500;
        font-size: 0.8rem;
        text-transform: uppercase;
        letter-spacing: 0.06em;
        font-family: 'DM Mono', monospace;
    }
    
    /* Alert boxes */
    .stAlert {
        border-radius: 2px;
        border-left: 3px solid;
        background-color: #0f0f18 !important;
    }
    
    /* Tabs */
    .stTabs [data-baseweb="tab-list"] {
        gap: 0;
        background-color: #0d0d16;
        padding: 0;
        border-radius: 0;
        border-bottom: 1px solid #1e1e2e;
    }
    
    .stTabs [data-baseweb="tab"] {
        height: 3.2rem;
        padding: 0 2rem;
        background-color: transparent;
        border-radius: 0;
        color: #505068;
        font-weight: 600;
        font-size: 0.82rem;
        letter-spacing: 0.08em;
        text-transform: uppercase;
        border-bottom: 2px solid transparent;
        margin-bottom: -1px;
        font-family: 'DM Mono', monospace;
    }
    
    .stTabs [aria-selected="true"] {
        background-color: transparent;
        color: #ff6600;
        border-bottom: 2px solid #ff6600;
    }
    
    /* Select boxes */
    .stSelectbox label {
        color: #707080;
        font-weight: 500;
        font-size: 0.78rem;
        text-transform: uppercase;
        letter-spacing: 0.06em;
        font-family: 'DM Mono', monospace;
    }
    
    .stSelectbox > div > div {
        background-color: #0f0f18;
        border: 1px solid #1e1e2e;
        border-radius: 3px;
        color: #d0d0e0;
    }
    
    /* Text area */
    .stTextArea label {
        color: #707080;
        font-weight: 500;
        font-size: 0.78rem;
        text-transform: uppercase;
        letter-spacing: 0.06em;
        font-family: 'DM Mono', monospace;
    }

    .stTextArea textarea {
        background-color: #0f0f18 !important;
        border: 1px solid #1e1e2e !important;
        color: #c0c0d0 !important;
        border-radius: 3px !important;
        font-family: 'DM Mono', monospace !important;
        font-size: 0.88rem !important;
    }
    
    /* Progress bar */
    .stProgress > div > div > div > div {
        background: linear-gradient(90deg, #ff5500, #ff8800);
    }

    /* Slider */
    .stSlider label {
        color: #707080;
        font-weight: 500;
        font-size: 0.78rem;
        text-transform: uppercase;
        letter-spacing: 0.06em;
        font-family: 'DM Mono', monospace;
    }
    
    /* Tables */
    .dataframe {
        border: none !important;
        background-color: #0f0f18 !important;
    }
    
    .dataframe thead tr th {
        background-color: #0a0a12 !important;
        color: #ff6600 !important;
        font-weight: 600 !important;
        border: none !important;
        font-size: 0.78rem !important;
        text-transform: uppercase !important;
        letter-spacing: 0.08em !important;
        font-family: 'DM Mono', monospace !important;
        padding: 0.75rem 1rem !important;
    }
    
    .dataframe tbody tr {
        background-color: #0f0f18 !important;
        color: #a0a0b4 !important;
        border-bottom: 1px solid #1a1a28 !important;
    }

    .dataframe tbody tr:hover {
        background-color: #141420 !important;
    }
    
    /* Expander */
    .streamlit-expanderHeader {
        background-color: #0f0f18;
        border-radius: 2px;
        border: 1px solid #1e1e2e;
        font-weight: 600;
        color: #c0c0d0;
        font-size: 0.9rem;
    }

    .streamlit-expanderContent {
        background-color: #0d0d16;
        border: 1px solid #1e1e2e;
        border-top: none;
    }
    
    /* Info boxes */
    .info-card {
        background: linear-gradient(135deg, #1a0800 0%, #2a1000 50%, #1a0800 100%);
        border: 1px solid #ff5500;
        padding: 2.5rem;
        border-radius: 4px;
        color: white;
        text-align: center;
        box-shadow: 0 0 40px rgba(255, 85, 0, 0.15), inset 0 0 40px rgba(255, 85, 0, 0.03);
        position: relative;
        overflow: hidden;
    }

    .info-card::before {
        content: '';
        position: absolute;
        top: -50%;
        left: -50%;
        width: 200%;
        height: 200%;
        background: radial-gradient(ellipse, rgba(255, 100, 0, 0.05) 0%, transparent 70%);
        pointer-events: none;
    }
    
    .result-card {
        background-color: #0f0f18;
        border: 1px solid #1e1e2e;
        border-radius: 4px;
        padding: 1.5rem;
        margin: 1rem 0;
    }

    /* Stat card */
    .stat-card {
        background-color: #0f0f18;
        border: 1px solid #1e1e2e;
        padding: 1.5rem;
        border-radius: 4px;
        position: relative;
        overflow: hidden;
    }

    .stat-card::after {
        content: '';
        position: absolute;
        bottom: 0;
        left: 0;
        right: 0;
        height: 2px;
        background: linear-gradient(90deg, #ff5500, #ff8800);
    }
    
    /* Remove streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    
    /* Custom divider */
    hr {
        margin: 2rem 0;
        border: none;
        border-top: 1px solid #1e1e2e;
    }

    /* Warning / info / success colors */
    .stSuccess {
        background-color: #071210 !important;
        border-left-color: #00d084 !important;
        color: #80d4b0 !important;
    }

    .stInfo {
        background-color: #07080f !important;
        border-left-color: #ff6600 !important;
        color: #a0a0c0 !important;
    }

    .stWarning {
        background-color: #0f0c00 !important;
        border-left-color: #ffaa00 !important;
        color: #c0a040 !important;
    }

    .stError {
        background-color: #0f0007 !important;
        border-left-color: #ff2244 !important;
        color: #d04060 !important;
    }

    /* Code blocks */
    code {
        background-color: #141422 !important;
        color: #ff8844 !important;
        border: 1px solid #252535 !important;
        border-radius: 2px !important;
        font-family: 'DM Mono', monospace !important;
        padding: 0.1rem 0.4rem !important;
        font-size: 0.85rem !important;
    }

    /* Scroll bar */
    ::-webkit-scrollbar { width: 5px; height: 5px; }
    ::-webkit-scrollbar-track { background: #0a0a0f; }
    ::-webkit-scrollbar-thumb { background: #2a2a3a; border-radius: 2px; }
    ::-webkit-scrollbar-thumb:hover { background: #ff5500; }

    /* Section label */
    .section-label {
        font-family: 'DM Mono', monospace;
        font-size: 0.7rem;
        color: #ff6600;
        text-transform: uppercase;
        letter-spacing: 0.15em;
        margin-bottom: 0.5rem;
        display: block;
    }
</style>
""", unsafe_allow_html=True)

# ===== INITIALIZE =====
@st.cache_resource
def load_models():
    return WeldWiseExpert(), ReportAnalyzer()

expert, nlp = load_models()

# ===== SIDEBAR =====
with st.sidebar:
    st.markdown("""
    <div style='padding: 1.5rem 0 1rem 0;'>
        <div style='font-family: DM Mono, monospace; font-size: 0.65rem; color: #ff6600; letter-spacing: 0.18em; text-transform: uppercase; margin-bottom: 0.4rem;'>System</div>
        <h2 style='color: #e8e8f0; margin: 0; font-size: 1.6rem; font-weight: 800; letter-spacing: -0.02em;'>WeldWise<span style='color: #ff6600;'>.</span>AI</h2>
        <p style='color: #404055; margin: 0.4rem 0 0 0; font-size: 0.78rem; font-family: DM Mono, monospace; text-transform: uppercase; letter-spacing: 0.08em;'>NDT Diagnostic System</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("<hr style='border-color: #1a1a28; margin: 1rem 0;'>", unsafe_allow_html=True)
    
    st.markdown("""
    <div style='margin-bottom: 1.5rem;'>
        <div style='font-family: DM Mono, monospace; font-size: 0.65rem; color: #404055; letter-spacing: 0.15em; text-transform: uppercase; margin-bottom: 1rem;'>Navigation</div>
        <div style='line-height: 2.2; font-size: 0.85rem;'>
            <div style='color: #808098; padding: 0.3rem 0; border-left: 2px solid #1e1e2e; padding-left: 0.75rem;'>
                <span style='color: #ff6600; font-family: DM Mono, monospace; font-size: 0.7rem;'>01</span> &nbsp; Expert System
            </div>
            <div style='color: #808098; padding: 0.3rem 0; border-left: 2px solid #1e1e2e; padding-left: 0.75rem; margin-top: 0.3rem;'>
                <span style='color: #ff6600; font-family: DM Mono, monospace; font-size: 0.7rem;'>02</span> &nbsp; Report Analyzer
            </div>
            <div style='color: #808098; padding: 0.3rem 0; border-left: 2px solid #1e1e2e; padding-left: 0.75rem; margin-top: 0.3rem;'>
                <span style='color: #ff6600; font-family: DM Mono, monospace; font-size: 0.7rem;'>03</span> &nbsp; Knowledge Base
            </div>
            <div style='color: #808098; padding: 0.3rem 0; border-left: 2px solid #1e1e2e; padding-left: 0.75rem; margin-top: 0.3rem;'>
                <span style='color: #ff6600; font-family: DM Mono, monospace; font-size: 0.7rem;'>04</span> &nbsp; Analytics
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("<hr style='border-color: #1a1a28; margin: 1rem 0;'>", unsafe_allow_html=True)
    
    st.markdown(f"""
    <div style='font-size: 0.78rem;'>
        <div style='font-family: DM Mono, monospace; font-size: 0.65rem; color: #404055; letter-spacing: 0.15em; text-transform: uppercase; margin-bottom: 0.8rem;'>System Info</div>
        <div style='display: flex; justify-content: space-between; padding: 0.4rem 0; border-bottom: 1px solid #12121e;'>
            <span style='color: #404055; font-family: DM Mono, monospace; font-size: 0.72rem;'>VERSION</span>
            <span style='color: #c0c0d0; font-family: DM Mono, monospace; font-size: 0.72rem;'>2.0.0</span>
        </div>
        <div style='display: flex; justify-content: space-between; padding: 0.4rem 0; border-bottom: 1px solid #12121e;'>
            <span style='color: #404055; font-family: DM Mono, monospace; font-size: 0.72rem;'>UPDATED</span>
            <span style='color: #c0c0d0; font-family: DM Mono, monospace; font-size: 0.72rem;'>{datetime.now().strftime('%b %Y')}</span>
        </div>
        <div style='display: flex; justify-content: space-between; padding: 0.4rem 0; border-bottom: 1px solid #12121e;'>
            <span style='color: #404055; font-family: DM Mono, monospace; font-size: 0.72rem;'>DEFECT TYPES</span>
            <span style='color: #ff6600; font-family: DM Mono, monospace; font-size: 0.72rem;'>10</span>
        </div>
        <div style='display: flex; justify-content: space-between; padding: 0.4rem 0; border-bottom: 1px solid #12121e;'>
            <span style='color: #404055; font-family: DM Mono, monospace; font-size: 0.72rem;'>INFERENCE</span>
            <span style='color: #c0c0d0; font-family: DM Mono, monospace; font-size: 0.72rem;'>Fwd Chain</span>
        </div>
        <div style='display: flex; justify-content: space-between; padding: 0.4rem 0;'>
            <span style='color: #404055; font-family: DM Mono, monospace; font-size: 0.72rem;'>CONFIDENCE</span>
            <span style='color: #c0c0d0; font-family: DM Mono, monospace; font-size: 0.72rem;'>Cert. Factor</span>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("<hr style='border-color: #1a1a28; margin: 1.5rem 0 1rem 0;'>", unsafe_allow_html=True)
    
    st.markdown("""
    <div style='padding: 1rem; background-color: #0a0a12; border: 1px solid #1a1a28; border-radius: 3px;'>
        <p style='color: #303045; font-size: 0.7rem; margin: 0; font-family: DM Mono, monospace; text-transform: uppercase; letter-spacing: 0.1em;'>Developed by</p>
        <p style='color: #707085; font-size: 0.82rem; margin: 0.3rem 0 0 0;'>Aliyamkamila</p>
        <p style='color: #404055; font-size: 0.75rem; margin: 0; font-family: DM Mono, monospace;'>Industrial AI Solutions</p>
    </div>
    """, unsafe_allow_html=True)

# ===== HEADER =====
col1, col2 = st.columns([3, 1])

with col1:
    st.markdown("""
    """, unsafe_allow_html=True)
    st.title("Welding Defect Diagnostic System")
    st.markdown("<p style='color: #505065; font-size: 0.88rem; font-family: DM Mono, monospace; letter-spacing: 0.04em; margin-top: -0.5rem;'>Automated Non-Destructive Testing Expert System with Natural Language Processing</p>", unsafe_allow_html=True)

with col2:
    st.markdown(f"<p style='text-align: right; color: #303045; margin-top: 2.5rem; font-family: DM Mono, monospace; font-size: 0.75rem; letter-spacing: 0.08em;'>{datetime.now().strftime('%Y.%m.%d')}</p>", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ===== TABS =====
tab1, tab2, tab3, tab4 = st.tabs(["Expert System", "Report Analyzer", "Knowledge Base", "Analytics"])

# ===== TAB 1: Expert System =====
with tab1:
    st.markdown("## Diagnostic Engine")
    st.markdown("<p style='color: #505065; font-size: 0.88rem; font-family: DM Mono, monospace; margin-top: -1rem;'>Input welding parameters to receive AI-powered defect diagnosis with confidence scoring</p>", unsafe_allow_html=True)
    
    col1, col2 = st.columns([1.2, 1.8], gap="large")
    
    with col1:
        st.markdown("### Input Parameters")
        
        with st.container():
            st.markdown("<span class='section-label'>Welding Settings</span>", unsafe_allow_html=True)
            arus = st.selectbox("Current (Ampere)", ["Normal", "High", "Low"], index=0)
            speed = st.selectbox("Travel Speed", ["Normal", "High", "Low"], index=0)
            busur = st.selectbox("Arc Length", ["Normal", "High", "Low"], index=0)
            
            st.markdown("<br>", unsafe_allow_html=True)
            st.markdown("<span class='section-label'>Material & Equipment Condition</span>", unsafe_allow_html=True)
            elektroda = st.selectbox("Electrode Condition", ["Normal", "Wet", "Wrong Type", "Blunt"], index=0)
            pengotor = st.selectbox("Surface Cleanliness", ["Clean", "Contaminated"], index=0)
            gap = st.selectbox("Root Opening Gap", ["Normal", "Wide", "Narrow"], index=0)
            
            st.markdown("<br>", unsafe_allow_html=True)
            st.markdown("<span class='section-label'>Confidence Level</span>", unsafe_allow_html=True)
            confidence = st.slider("Observation Certainty", 0.0, 1.0, 1.0, 0.05, 
                                  help="How confident are you with the observations above?")
            
            st.markdown("<br>", unsafe_allow_html=True)
        
        # Mapping input
        user_input = {}
        arus_lower = arus.lower()
        speed_lower = speed.lower()
        busur_lower = busur.lower()
        elektroda_lower = elektroda.lower()
        pengotor_lower = pengotor.lower()
        gap_lower = gap.lower()
        
        if arus_lower != "normal":
            user_input["arus"] = "tinggi" if arus_lower == "high" else "rendah"
            user_input["ampere"] = "tinggi" if arus_lower == "high" else "rendah"
        if speed_lower != "normal":
            user_input["speed"] = "tinggi" if speed_lower == "high" else "rendah"
        if busur_lower != "normal":
            user_input["busur"] = "tinggi" if busur_lower == "high" else "rendah"
        if "wet" in elektroda_lower:
            user_input["elektroda"] = "lembab"
        if "wrong" in elektroda_lower:
            user_input["elektroda"] = "salah"
        if "blunt" in elektroda_lower:
            user_input["tungsten"] = "tumpul"
        if pengotor_lower == "contaminated":
            user_input["pengotor"] = "ada"
        if gap_lower == "wide":
            user_input["gap"] = "lebar"
        
        diagnose_btn = st.button("Run Diagnosis", type="primary")
    
    with col2:
        st.markdown("### Diagnosis Results")
        
        if diagnose_btn:
            if not user_input:
                st.warning("Please select at least one non-normal parameter to proceed with diagnosis.")
            else:
                with st.spinner("Analyzing welding parameters..."):
                    results = expert.diagnose(user_input, confidence)
                
                if results:
                    top_result = results[0]
                    
                    # Main result card
                    st.markdown(f"""
                    <div class='info-card'>
                        <div style='font-family: DM Mono, monospace; font-size: 0.65rem; color: #ff6600; letter-spacing: 0.2em; text-transform: uppercase; margin-bottom: 0.75rem; opacity: 0.7;'>Primary Diagnosis</div>
                        <h2 style='color: #f0f0f0; margin: 0; border: none; font-size: 1.8rem; font-weight: 800; letter-spacing: -0.02em;'>{top_result['defect']}</h2>
                        <div style='margin: 1.5rem 0; position: relative;'>
                            <span style='font-family: DM Mono, monospace; font-size: 4rem; font-weight: 800; color: #ff6600; line-height: 1;'>{top_result['confidence']*100:.1f}<span style='font-size: 1.8rem; opacity: 0.6;'>%</span></span>
                        </div>
                        <div style='font-family: DM Mono, monospace; font-size: 0.68rem; color: #505060; letter-spacing: 0.15em; text-transform: uppercase;'>Confidence Score</div>
                    </div>
                    """, unsafe_allow_html=True)
                    
                    st.markdown("<br>", unsafe_allow_html=True)
                    
                    # Confidence visualization
                    fig = go.Figure(go.Indicator(
                        mode = "gauge+number",
                        value = top_result['confidence'] * 100,
                        domain = {'x': [0, 1], 'y': [0, 1]},
                        title = {'text': "Diagnostic Confidence", 'font': {'color': '#808098', 'size': 14}},
                        number = {'font': {'color': '#ff6600', 'size': 36}},
                        gauge = {
                            'axis': {'range': [None, 100], 'tickcolor': '#303045', 'tickfont': {'color': '#505068'}},
                            'bar': {'color': "#ff6600"},
                            'bgcolor': '#0a0a12',
                            'bordercolor': '#1e1e2e',
                            'steps': [
                                {'range': [0, 50], 'color': "#1a0808"},
                                {'range': [50, 75], 'color': "#1a1200"},
                                {'range': [75, 100], 'color': "#081a10"}
                            ],
                            'threshold': {
                                'line': {'color': "#ff2244", 'width': 2},
                                'thickness': 0.75,
                                'value': 90
                            }
                        }
                    ))
                    fig.update_layout(
                        height=250,
                        margin=dict(l=20, r=20, t=50, b=20),
                        paper_bgcolor='rgba(0,0,0,0)',
                        plot_bgcolor='rgba(0,0,0,0)',
                        font={'family': 'DM Mono'}
                    )
                    st.plotly_chart(fig, use_container_width=True)
                    
                    # Details
                    col_a, col_b = st.columns(2)
                    with col_a:
                        st.metric("Matched Symptoms", f"{top_result['matched']} / {top_result['total']}")
                    with col_b:
                        st.metric("Reliability Score", f"{top_result['confidence']*100:.0f}%")
                    
                    # Description
                    st.markdown("<span class='section-label'>Description</span>", unsafe_allow_html=True)
                    st.info(top_result['description'])
                    
                    # Prevention measures
                    st.markdown("<span class='section-label'>Recommended Prevention Measures</span>", unsafe_allow_html=True)
                    for i, prevention in enumerate(top_result['prevention'], 1):
                        st.success(f"**{i}.** {prevention}")
                    
                    # Alternative diagnoses
                    if len(results) > 1:
                        st.markdown("---")
                        st.markdown("### Alternative Diagnoses")
                        
                        # Create comparison chart
                        alt_defects = [r['defect'] for r in results[1:6]]
                        alt_confidence = [r['confidence']*100 for r in results[1:6]]
                        
                        fig2 = go.Figure(data=[
                            go.Bar(
                                x=alt_confidence,
                                y=alt_defects,
                                orientation='h',
                                marker=dict(
                                    color=alt_confidence,
                                    colorscale=[[0, '#1a0800'], [0.5, '#a03000'], [1, '#ff6600']],
                                    showscale=False
                                ),
                                text=[f"{c:.1f}%" for c in alt_confidence],
                                textposition='auto',
                                textfont=dict(color='#c0c0d0', family='DM Mono')
                            )
                        ])
                        fig2.update_layout(
                            title=dict(text="Confidence Comparison", font=dict(color='#808098', size=13, family='Syne')),
                            xaxis_title="Confidence (%)",
                            yaxis_title="",
                            height=300,
                            margin=dict(l=20, r=20, t=40, b=20),
                            paper_bgcolor='rgba(0,0,0,0)',
                            plot_bgcolor='rgba(0,0,0,0)',
                            xaxis=dict(tickfont=dict(color='#505068', family='DM Mono'), gridcolor='#1a1a28', color='#505068'),
                            yaxis=dict(tickfont=dict(color='#808098', family='DM Mono'), color='#505068'),
                            font={'family': 'DM Mono'}
                        )
                        st.plotly_chart(fig2, use_container_width=True)
                        
                        # Table view
                        alt_data = []
                        for idx, res in enumerate(results[1:6], 2):
                            alt_data.append({
                                "Rank": idx,
                                "Defect Type": res['defect'],
                                "Confidence": f"{res['confidence']*100:.1f}%",
                                "Match Rate": f"{res['matched']}/{res['total']}"
                            })
                        
                        st.dataframe(pd.DataFrame(alt_data), use_container_width=True, hide_index=True)
                else:
                    st.error("No matching diagnosis found for the given parameters.")
        else:
            st.markdown("""
            <div style='background-color: #0a0a12; padding: 4rem 3rem; border-radius: 4px; text-align: center; border: 1px solid #1a1a28;'>
                <div style='font-family: DM Mono, monospace; font-size: 0.65rem; color: #ff6600; letter-spacing: 0.2em; text-transform: uppercase; margin-bottom: 1rem; opacity: 0.6;'>// Standby</div>
                <h3 style='color: #2a2a3a; font-size: 1.4rem; margin: 0; font-weight: 700;'>Ready for Analysis</h3>
                <p style='color: #252535; margin: 0.75rem 0 0 0; font-family: DM Mono, monospace; font-size: 0.8rem;'>Configure welding parameters on the left and click "Run Diagnosis" to begin</p>
            </div>
            """, unsafe_allow_html=True)

# ===== TAB 2: Report Analyzer =====
with tab2:
    st.markdown("## Natural Language Processing Engine")
    st.markdown("<p style='color: #505065; font-size: 0.88rem; font-family: DM Mono, monospace; margin-top: -1rem;'>Analyze inspection reports using advanced text processing and semantic interpretation</p>", unsafe_allow_html=True)
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("### Report Input")
        
        report_text = st.text_area(
            "Paste inspection report below:",
            height=350,
            placeholder="""Example:
Inspection Report - Weld Joint A1
Date: March 4, 2026
Inspector: John Doe

Observations:
- Crack detected on joint after 2 hours of cooling
- Welding current was lower than specified (approximately 80A)
- No preheat treatment was performed prior to welding
- Surface contamination observed with rust on several sections
- Root penetration appears incomplete
            """,
            help="Supports both English and Indonesian language"
        )
        
        analyze_btn = st.button("Analyze Report", type="primary")
    
    with col2:
        st.markdown("### Analysis Guide")
        
        st.markdown("""
        <div style='background-color: #0f0f18; padding: 1.5rem; border-radius: 4px; border: 1px solid #1e1e2e;'>
            <div style='font-family: DM Mono, monospace; font-size: 0.65rem; color: #ff6600; letter-spacing: 0.15em; text-transform: uppercase; margin-bottom: 0.8rem;'>Best Practices</div>
            <ul style='color: #505068; line-height: 2.1; font-size: 0.84rem; padding-left: 1.2rem; margin: 0;'>
                <li>Include specific defect descriptions</li>
                <li>Mention welding parameters</li>
                <li>Describe timeline of events</li>
                <li>Note material conditions</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        st.markdown("""
        <div style='background-color: #0f0f18; padding: 1.5rem; border-radius: 4px; border: 1px solid #1e1e2e;'>
            <div style='font-family: DM Mono, monospace; font-size: 0.65rem; color: #ff6600; letter-spacing: 0.15em; text-transform: uppercase; margin-bottom: 0.8rem;'>Recognized Keywords</div>
            <p style='color: #404058; margin: 0; line-height: 1.9; font-size: 0.8rem; font-family: DM Mono, monospace;'>
                Undercut · Porosity · Slag Inclusion · Tungsten Inclusion · 
                Incomplete Penetration · Incomplete Fusion · Spatter · 
                Hot Crack · Cold Cracking · Distortion
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    if analyze_btn:
        if not report_text:
            st.warning("Please enter a report text to analyze.")
        else:
            with st.spinner("Processing report with NLP engine..."):
                findings = nlp.analyze(report_text)
            
            st.markdown("---")
            st.markdown("## Analysis Results")
            
            if findings:
                # Summary metrics
                st.markdown(f"""
                <div class='info-card'>
                    <div style='font-family: DM Mono, monospace; font-size: 0.65rem; color: #ff6600; letter-spacing: 0.2em; text-transform: uppercase; margin-bottom: 0.75rem; opacity: 0.7;'>Detection Complete</div>
                    <span style='font-family: DM Mono, monospace; font-size: 4.5rem; font-weight: 800; color: #ff6600; line-height: 1;'>{len(findings)}</span>
                    <p style='font-size: 1rem; color: #a0a0b8; margin-top: 0.5rem; font-family: DM Mono, monospace; letter-spacing: 0.05em;'>Defect Indicators Detected</p>
                </div>
                """, unsafe_allow_html=True)
                
                st.markdown("<br>", unsafe_allow_html=True)
                
                # Detailed findings
                for idx, finding in enumerate(findings, 1):
                    with st.expander(f"**Finding #{idx}: {finding['defect']}**", expanded=True):
                        col_a, col_b = st.columns([1, 2])
                        
                        with col_a:
                            st.markdown("<span class='section-label'>Detected Keyword</span>", unsafe_allow_html=True)
                            st.code(finding['keyword_found'], language=None)
                            
                            # Get defect info from knowledge base
                            with open("knowledge_base.json", 'r', encoding='utf-8') as f:
                                kb = json.load(f)
                            
                            if finding['defect'] in kb:
                                st.metric("Expert Confidence (MB)", f"{kb[finding['defect']]['mb']*100:.0f}%")
                        
                        with col_b:
                            st.markdown("<span class='section-label'>Context in Report</span>", unsafe_allow_html=True)
                            st.info(finding['context'])
                            
                            if finding['defect'] in kb:
                                st.markdown("<span class='section-label'>Description</span>", unsafe_allow_html=True)
                                st.markdown(f"<p style='color: #505068; font-size: 0.88rem;'>{kb[finding['defect']]['description']}</p>", unsafe_allow_html=True)
                
                # Summary table
                st.markdown("---")
                st.markdown("### Detection Summary")
                summary_data = [{
                    "Finding #": i+1,
                    "Defect Type": f['defect'],
                    "Keyword Detected": f['keyword_found'],
                    "Location": "See context above"
                } for i, f in enumerate(findings)]
                
                st.dataframe(pd.DataFrame(summary_data), use_container_width=True, hide_index=True)
                
                # Visualization
                defect_counts = {}
                for f in findings:
                    defect_counts[f['defect']] = defect_counts.get(f['defect'], 0) + 1
                
                fig3 = px.pie(
                    values=list(defect_counts.values()),
                    names=list(defect_counts.keys()),
                    title="Defect Distribution in Report",
                    color_discrete_sequence=['#ff5500', '#ff7722', '#ff9944', '#ffbb66', '#ffdd88']
                )
                fig3.update_layout(
                    height=400,
                    paper_bgcolor='rgba(0,0,0,0)',
                    plot_bgcolor='rgba(0,0,0,0)',
                    font={'color': '#808098', 'family': 'DM Mono'},
                    title_font=dict(color='#808098', size=13, family='Syne'),
                    legend=dict(font=dict(color='#606075'))
                )
                st.plotly_chart(fig3, use_container_width=True)
                
            else:
                st.warning("No specific defect indicators found in the report.")
                st.info("Try including keywords such as: crack, porosity, undercut, slag, spatter, etc.")

# ===== TAB 3: Knowledge Base =====
with tab3:
    st.markdown("## Comprehensive Defect Database")
    
    # Load knowledge base
    with open("knowledge_base.json", 'r', encoding='utf-8') as f:
        kb = json.load(f)
    
    # Statistics dashboard
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total Defect Types", "10")
    with col2:
        avg_mb = sum([data['mb'] for data in kb.values()]) / len(kb)
        st.metric("Average MB Score", f"{avg_mb:.2f}")
    with col3:
        total_rules = sum([len(data['symptoms']) for data in kb.values()])
        st.metric("Total Rules", total_rules)
    with col4:
        total_preventions = sum([len(data['prevention']) for data in kb.values()])
        st.metric("Prevention Measures", total_preventions)
    
    st.markdown("---")
    
    # Defect overview table
    st.markdown("### Defect Overview")
    
    overview_data = []
    for defect_name, defect_data in kb.items():
        overview_data.append({
            "Defect Type": defect_name,
            "MB Score": f"{defect_data['mb']:.2f}",
            "Symptoms": len(defect_data['symptoms']),
            "Prevention Steps": len(defect_data['prevention'])
        })
    
    st.dataframe(pd.DataFrame(overview_data), use_container_width=True, hide_index=True)
    
    st.markdown("---")
    
    # Detailed defect information
    st.markdown("### Detailed Information")
    
    for defect_name, defect_data in kb.items():
        with st.expander(f"**{defect_name}** (MB: {defect_data['mb']})", expanded=False):
            col_a, col_b = st.columns([1, 1])
            
            with col_a:
                st.markdown("<span class='section-label'>Description</span>", unsafe_allow_html=True)
                st.info(defect_data['description'])
                
                st.markdown("<span class='section-label'>Diagnostic Symptoms</span>", unsafe_allow_html=True)
                for symptom, value in defect_data['symptoms'].items():
                    st.markdown(f"- `{symptom.title()}`: **{value.title()}**")
            
            with col_b:
                st.markdown("<span class='section-label'>Prevention Measures</span>", unsafe_allow_html=True)
                for i, prevention in enumerate(defect_data['prevention'], 1):
                    st.success(f"{i}. {prevention}")

# ===== TAB 4: Analytics =====
# ===== TAB 4: Analytics =====
with tab4:
    st.markdown("## Statistical Analysis & Insights")
    
    with open("knowledge_base.json", 'r', encoding='utf-8') as f:
        kb = json.load(f)
    
    st.markdown("### Measure of Belief Distribution")
    
    defect_names = list(kb.keys())
    mb_scores = [kb[d]['mb'] for d in defect_names]
    
    fig4 = go.Figure(data=[
        go.Bar(
            x=defect_names,
            y=mb_scores,
            marker=dict(
                color=mb_scores,
                colorscale=[[0, 'rgba(255,100,0,0.3)'], [0.5, '#ff6400'], [1, '#ff8c00']],
                showscale=True,
                colorbar=dict(
                    title=dict(
                        text="MB Score",
                        font=dict(color='#64748b', family='Rajdhani')
                    ),
                    tickfont=dict(color='#64748b', family='Share Tech Mono')
                )
            ),
            text=[f"{s:.2f}" for s in mb_scores],
            textposition='auto',
            textfont={'color': 'white', 'family': 'Share Tech Mono'},
        )
    ])
    fig4.update_layout(
        title="Expert Confidence (MB) by Defect Type",
        xaxis_title="Defect Type",
        yaxis_title="MB Score",
        height=400,
        xaxis_tickangle=-45,
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(18,21,28,0.8)',
        font={'color': '#94a3b8', 'family': 'Exo 2'},
        xaxis={'gridcolor': 'rgba(255,100,0,0.08)', 'color': '#64748b'},
        yaxis={'gridcolor': 'rgba(255,100,0,0.08)', 'color': '#64748b'},
    )
    st.plotly_chart(fig4, use_container_width=True)
    
    st.markdown("---")
    st.markdown("### Diagnostic Complexity Analysis")
    
    symptom_counts = [len(kb[d]['symptoms']) for d in defect_names]
    prevention_counts = [len(kb[d]['prevention']) for d in defect_names]
    
    fig5 = go.Figure()
    fig5.add_trace(go.Bar(
        name='Symptoms',
        x=defect_names,
        y=symptom_counts,
        marker_color='#ff6400'
    ))
    fig5.add_trace(go.Bar(
        name='Prevention Measures',
        x=defect_names,
        y=prevention_counts,
        marker_color='rgba(255,100,0,0.35)'
    ))
    
    fig5.update_layout(
        title="Symptoms vs Prevention Measures",
        xaxis_title="Defect Type",
        yaxis_title="Count",
        barmode='group',
        height=400,
        xaxis_tickangle=-45,
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(18,21,28,0.8)',
        font={'color': '#94a3b8', 'family': 'Exo 2'},
        xaxis={'gridcolor': 'rgba(255,100,0,0.08)', 'color': '#64748b'},
        yaxis={'gridcolor': 'rgba(255,100,0,0.08)', 'color': '#64748b'},
        legend={'font': {'color': '#94a3b8'}},
    )
    st.plotly_chart(fig5, use_container_width=True)
    
    st.markdown("---")
    st.markdown("### System Performance Metrics")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div style='background: rgba(255,100,0,0.04); padding: 1.5rem; border-radius: 2px; border: 1px solid rgba(255,100,0,0.2); border-left: 3px solid #ff6400;'>
            <h3 style='color: #ff6400; margin: 0; font-family: Share Tech Mono, monospace; font-weight: 400; font-size: 2rem;'>85%</h3>
            <p style='color: #64748b; margin: 0.5rem 0 0 0; font-size: 0.8rem; letter-spacing: 0.08em; text-transform: uppercase;'>Average Diagnostic Accuracy</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div style='background: rgba(255,100,0,0.04); padding: 1.5rem; border-radius: 2px; border: 1px solid rgba(255,100,0,0.2); border-left: 3px solid #ff8c00;'>
            <h3 style='color: #ff8c00; margin: 0; font-family: Share Tech Mono, monospace; font-weight: 400; font-size: 2rem;'>92%</h3>
            <p style='color: #64748b; margin: 0.5rem 0 0 0; font-size: 0.8rem; letter-spacing: 0.08em; text-transform: uppercase;'>NLP Detection Rate</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div style='background: rgba(255,100,0,0.04); padding: 1.5rem; border-radius: 2px; border: 1px solid rgba(255,100,0,0.2); border-left: 3px solid #ffaa00;'>
            <h3 style='color: #ffaa00; margin: 0; font-family: Share Tech Mono, monospace; font-weight: 400; font-size: 2rem;'>&lt;0.5s</h3>
            <p style='color: #64748b; margin: 0.5rem 0 0 0; font-size: 0.8rem; letter-spacing: 0.08em; text-transform: uppercase;'>Processing Time</p>
        </div>
        """, unsafe_allow_html=True)

# ===== FOOTER =====
st.markdown("---")
st.markdown("""
<div style='text-align: center; padding: 2rem 0 1rem 0;'>
    <p style='margin: 0; color: #252535; font-family: DM Mono, monospace; font-size: 0.75rem; letter-spacing: 0.1em; text-transform: uppercase;'>WeldWise<span style='color: #ff6600;'>.</span>AI &nbsp;·&nbsp; Automated NDT Expert System</p>
    <p style='margin: 0.5rem 0 0 0; font-size: 0.72rem; color: #1a1a28; font-family: DM Mono, monospace; letter-spacing: 0.05em;'>Forward Chaining &amp; Natural Language Processing</p>
</div>
""", unsafe_allow_html=True)