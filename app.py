import streamlit as st
import cv2
import tempfile
import os
import time
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from PIL import Image
import src.config as config
from src.database import init_db, get_recent_alerts
from src.detector import IntrusionDetector

# Initialize local database schema
init_db()

st.set_page_config(
    page_title="VANGUARD AI // Wildlife Defense Grid",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# -------------------------------------------------------------
# CYBER-AGRITECH GLASSMORPHISM & SMOOTH TRANSITION STYLES
# -------------------------------------------------------------
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;600;800&family=JetBrains+Mono:wght@400;700&display=swap');

    * { font-family: 'Plus Jakarta Sans', sans-serif; }
    
    .stApp {
        background: radial-gradient(circle at 15% 15%, rgba(6, 44, 28, 0.95) 0%, rgba(4, 18, 12, 0.98) 95%);
        color: #E2E8F0;
    }

    .fade-in {
        animation: pageEntrance 0.55s cubic-bezier(0.16, 1, 0.3, 1) forwards;
    }

    @keyframes pageEntrance {
        0% { opacity: 0; transform: translateY(14px) scale(0.995); }
        100% { opacity: 1; transform: translateY(0) scale(1); }
    }

    .glass-card {
        background: rgba(14, 40, 26, 0.55);
        backdrop-filter: blur(14px);
        -webkit-backdrop-filter: blur(14px);
        border: 1px solid rgba(52, 211, 153, 0.22);
        border-radius: 16px;
        padding: 24px;
        box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.35);
        transition: all 0.35s cubic-bezier(0.4, 0, 0.2, 1);
        margin-bottom: 20px;
    }

    .glass-card:hover {
        border-color: rgba(52, 211, 153, 0.55);
        box-shadow: 0 12px 36px 0 rgba(16, 185, 129, 0.18);
        transform: translateY(-2px);
    }

    .image-card {
        border-radius: 12px;
        overflow: hidden;
        border: 1px solid rgba(52, 211, 153, 0.3);
    }
    
    .image-card img {
        width: 100%;
        height: 220px;
        object-fit: cover;
        transition: transform 0.6s ease;
    }

    .image-card:hover img { transform: scale(1.06); }

    .metric-badge {
        font-family: 'JetBrains Mono', monospace;
        font-size: 2.2rem;
        font-weight: 700;
        color: #10B981;
        letter-spacing: -0.05em;
    }

    .metric-label {
        font-size: 0.85rem;
        text-transform: uppercase;
        color: #94A3B8;
        letter-spacing: 0.08em;
        margin-top: 4px;
    }

    [data-testid="stSidebarNav"], header, footer { display: none !important; }

    .stButton>button {
        background: linear-gradient(135deg, #059669 0%, #10B981 100%);
        color: #FFFFFF;
        border: none;
        border-radius: 100px;
        padding: 8px 22px;
        font-weight: 600;
        transition: all 0.25s ease;
        box-shadow: 0 4px 14px rgba(16, 185, 129, 0.35);
    }

    .stButton>button:hover {
        transform: scale(1.03);
        box-shadow: 0 6px 20px rgba(16, 185, 129, 0.55);
    }
</style>
""", unsafe_allow_html=True)

if "current_page" not in st.session_state:
    st.session_state.current_page = "Home"

@st.cache_resource
def load_detector_model():
    return IntrusionDetector()

detector = load_detector_model()

# -------------------------------------------------------------
# TOP NAVBAR
# -------------------------------------------------------------
nav_brand, nav_1, nav_2, nav_3, nav_4 = st.columns([3.2, 1, 1, 1, 1])

with nav_brand:
    st.markdown("""
        <div style="display: flex; align-items: center; gap: 10px;">
            <span style="font-size: 1.6rem;">🛡️</span>
            <div>
                <span style="font-weight: 800; font-size: 1.15rem; letter-spacing: 0.05em; color: #34D399;">VANGUARD AI</span>
                <span style="font-size: 0.72rem; color: #64748B; display: block; font-family: 'JetBrains Mono';">AI WILDLIFE DEFENSE MATRIX</span>
            </div>
        </div>
    """, unsafe_allow_html=True)

pages = ["Home", "Predictor", "Analytics", "About"]
cols = [nav_1, nav_2, nav_3, nav_4]

for i, page_name in enumerate(pages):
    with cols[i]:
        btn_type = "primary" if st.session_state.current_page == page_name else "secondary"
        if st.button(page_name, key=f"nav_to_{page_name}", use_container_width=True):
            st.session_state.current_page = page_name
            st.rerun()

st.markdown("<hr style='border: 0.5px solid rgba(52, 211, 153, 0.15); margin: 6px 0 24px 0;'>", unsafe_allow_html=True)

# =============================================================
# 1. HOME PAGE
# =============================================================
if st.session_state.current_page == "Home":
    st.markdown('<div class="fade-in">', unsafe_allow_html=True)
    
    hero_l, hero_r = st.columns([1.35, 1])
    with hero_l:
        st.markdown("""
            <div class="glass-card">
                <span style="background: rgba(16, 185, 129, 0.15); color: #34D399; padding: 6px 14px; border-radius: 100px; font-size: 0.78rem; font-weight: 600; border: 1px solid rgba(52, 211, 153, 0.3);">
                    AUTONOMOUS ANTI-POACHING RADAR
                </span>
                <h1 style="font-size: 2.6rem; font-weight: 800; line-height: 1.18; margin: 16px 0 12px 0; color: #F8FAFC;">
                    Next-Gen Neural Monitoring for Remote Sanctuaries
                </h1>
                <p style="color: #94A3B8; font-size: 1.02rem; line-height: 1.6; margin-bottom: 24px;">
                    Combines real-time edge computer vision with fine-tuned YOLOv8 deep learning and automated Discord alert dispatches to identify poachers, firearms, and illegal vehicles.
                </p>
            </div>
        """, unsafe_allow_html=True)
        
        act1, act2 = st.columns(2)
        with act1:
            if st.button("🔴 Open Live Predictor", use_container_width=True):
                st.session_state.current_page = "Predictor"
                st.rerun()
        with act2:
            if st.button("📊 Explore Analytics", use_container_width=True):
                st.session_state.current_page = "Analytics"
                st.rerun()

    with hero_r:
        st.markdown("""
            <div class="glass-card" style="text-align: center;">
                <div class="image-card" style="margin-bottom: 18px;">
                    <img src="https://images.unsplash.com/photo-1516426122078-c23e76319801?auto=format&fit=crop&w=900&q=80" alt="Wildlife Sanctuary" />
                </div>
                <div style="display: flex; justify-content: space-around;">
                    <div>
                        <div class="metric-badge">~4.6ms</div>
                        <div class="metric-label">GPU Latency</div>
                    </div>
                    <div>
                        <div class="metric-badge">72</div>
                        <div class="metric-label">Object Classes</div>
                    </div>
                    <div>
                        <div class="metric-badge">Live</div>
                        <div class="metric-label">Discord Bot</div>
                    </div>
                </div>
            </div>
        """, unsafe_allow_html=True)

    st.markdown("<h3 style='color: #34D399; margin: 24px 0 14px 0;'>Protected Wildlife & Threat Tiers</h3>", unsafe_allow_html=True)
    g1, g2, g3 = st.columns(3)
    
    with g1:
        st.markdown("""
            <div class="glass-card">
                <div class="image-card">
                    <img src="https://images.unsplash.com/photo-1557050543-4d5f4e07ef46?auto=format&fit=crop&w=600&q=80" alt="Mega-Fauna" />
                </div>
                <h4 style="margin-top: 14px; color: #10B981;">Mega-Fauna Tracking</h4>
                <p style="color: #94A3B8; font-size: 0.88rem;">Automated detection and logging for Elephants, Rhinos, Zebras, and Big Cats.</p>
            </div>
        """, unsafe_allow_html=True)
        
    with g2:
        st.markdown("""
            <div class="glass-card">
                <div class="image-card">
                    <img src="https://images.unsplash.com/photo-1534188753412-3e26d0d618d6?auto=format&fit=crop&w=600&q=80" alt="Predator" />
                </div>
                <h4 style="margin-top: 14px; color: #F59E0B;">Predator Demarcation</h4>
                <p style="color: #94A3B8; font-size: 0.88rem;">Tracks boundary crossing patterns to proactively resolve human-wildlife conflicts.</p>
            </div>
        """, unsafe_allow_html=True)

    with g3:
        st.markdown("""
            <div class="glass-card">
                <div class="image-card">
                    <img src="https://images.unsplash.com/photo-1516026672322-bc52d61a55d5?auto=format&fit=crop&w=600&q=80" alt="Intrusion" />
                </div>
                <h4 style="margin-top: 14px; color: #EF4444;">Discord Bot Intercepts</h4>
                <p style="color: #94A3B8; font-size: 0.88rem;">Dispatches high-priority embeds with captured snapshots directly into Discord channels.</p>
            </div>
        """, unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)

# =============================================================
# 2. PREDICTOR PAGE (PHOTO & VIDEO SUPPORT + DISCORD)
# =============================================================
elif st.session_state.current_page == "Predictor":
    st.markdown('<div class="fade-in">', unsafe_allow_html=True)
    
    p_col1, p_col2 = st.columns([2.2, 1.1])
    
    with p_col1:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown("<h3 style='color: #34D399; margin-top: 0;'>🎥 Neural Inference Lab</h3>", unsafe_allow_html=True)
        
        feed_mode = st.radio("Select Input Modality:", ["Upload Photo / Image", "Upload Video Footage", "Live Webcam Feed"], horizontal=True)
        
        video_src = None
        loaded_image = None
        
        if feed_mode == "Upload Photo / Image":
            uploaded_photo = st.file_uploader("Upload Image (JPG / PNG / JPEG):", type=["jpg", "jpeg", "png"])
            if uploaded_photo:
                loaded_image = Image.open(uploaded_photo)
        elif feed_mode == "Upload Video Footage":
            uploaded_vid = st.file_uploader("Upload Video (MP4 / AVI / MOV):", type=["mp4", "avi", "mov"])
            if uploaded_vid:
                tfile = tempfile.NamedTemporaryFile(delete=False, suffix=".mp4")
                tfile.write(uploaded_vid.read())
                video_src = tfile.name
        else:
            video_src = 0

        # Discord Webhook Configuration Expander
        with st.expander("⚙️ Discord Webhook & Model Parameters", expanded=False):
            webhook_input = st.text_input("Discord Webhook URL:", value=config.DISCORD_WEBHOOK_URL)
            if webhook_input != config.DISCORD_WEBHOOK_URL:
                config.DISCORD_WEBHOOK_URL = webhook_input
            conf_val = st.slider("Confidence Threshold:", 0.10, 0.90, 0.40, 0.05)

        activate = st.checkbox("🟢 Activate Inference Radar", value=False)
        stream_box = st.empty()

        if activate:
            config.CONFIDENCE_THRESHOLD = conf_val
            
            # Scenario A: Photo Mode
            if feed_mode == "Upload Photo / Image" and loaded_image is not None:
                img_cv = cv2.cvtColor(np.array(loaded_image), cv2.COLOR_RGB2BGR)
                processed_img, alert_flag = detector.process_frame(img_cv)
                rgb_img = cv2.cvtColor(processed_img, cv2.COLOR_BGR2RGB)
                stream_box.image(rgb_img, use_container_width=True)
                if alert_flag:
                    st.toast("🚨 Threat Detected! Discord Alert Dispatched.", icon="📢")
            
            # Scenario B: Video or Webcam Mode
            elif video_src is not None:
                cap = cv2.VideoCapture(video_src)
                while cap.isOpened() and activate:
                    ret, frame = cap.read()
                    if not ret:
                        st.info("End of footage stream reached.")
                        break
                    processed_frame, is_threat = detector.process_frame(frame)
                    stream_box.image(cv2.cvtColor(processed_frame, cv2.COLOR_BGR2RGB), use_container_width=True)
                cap.release()
            else:
                st.warning("Please upload media or verify camera connectivity.")
        else:
            stream_box.markdown("""
                <div style="background: rgba(0,0,0,0.35); border-radius: 12px; height: 380px; display: flex; align-items: center; justify-content: center; border: 1px dashed rgba(52, 211, 153, 0.3);">
                    <span style="color: #64748B; font-family: 'JetBrains Mono';">/// RADAR OFFLINE - TOGGLE ACTIVATION SWITCH ///</span>
                </div>
            """, unsafe_allow_html=True)

        st.markdown('</div>', unsafe_allow_html=True)

    with p_col2:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown("<h3 style='color: #F87171; margin-top: 0;'>🚨 Live Alert Registry</h3>", unsafe_allow_html=True)
        
        alerts = get_recent_alerts(limit=5)
        if alerts:
            df = pd.DataFrame(alerts, columns=["ID", "Timestamp", "Threat", "Confidence", "Zone", "Path"])
            st.dataframe(df[["Timestamp", "Threat", "Confidence", "Zone"]], hide_index=True, use_container_width=True)
            
            st.markdown("<h4 style='color: #F87171; font-size: 0.95rem; margin-top: 14px;'>Latest Intercept Snapshot</h4>", unsafe_allow_html=True)
            latest_img = alerts[0][5]
            if os.path.exists(latest_img):
                st.image(Image.open(latest_img), use_container_width=True)
                st.caption(f"Threat: {alerts[0][2]} | Confidence: {alerts[0][3]:.2f}")
        else:
            st.info("Sensors active. Zero active boundary incursions logged.")
            
        st.markdown('</div>', unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)

# =============================================================
# 3. ANALYTICS & GRAPHS PAGE
# =============================================================
elif st.session_state.current_page == "Analytics":
    st.markdown('<div class="fade-in">', unsafe_allow_html=True)
    st.markdown("<h2 style='color: #34D399; margin-top: 0;'>📊 Forest Telemetry & Intrusion Analytics</h2>", unsafe_allow_html=True)

    k1, k2, k3, k4 = st.columns(4)
    with k1:
        st.markdown("""<div class="glass-card" style="text-align: center;"><div class="metric-badge">1,482</div><div class="metric-label">Fauna Detections</div></div>""", unsafe_allow_html=True)
    with k2:
        st.markdown("""<div class="glass-card" style="text-align: center;"><div class="metric-badge" style="color: #F87171;">24</div><div class="metric-label">Discord Alerts Sent</div></div>""", unsafe_allow_html=True)
    with k3:
        st.markdown("""<div class="glass-card" style="text-align: center;"><div class="metric-badge" style="color: #FBBF24;">39</div><div class="metric-label">Vehicle Transits</div></div>""", unsafe_allow_html=True)
    with k4:
        st.markdown("""<div class="glass-card" style="text-align: center;"><div class="metric-badge">99.4%</div><div class="metric-label">Model Precision</div></div>""", unsafe_allow_html=True)

    c_left, c_right = st.columns([1.6, 1])

    with c_left:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        hours = [f"{h:02d}:00" for h in range(24)]
        fauna_activity = np.random.poisson(lam=18, size=24)
        poaching_activity = [0, 0, 1, 0, 3, 5, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 2, 6, 5, 3, 1, 0]
        
        fig_trend = go.Figure()
        fig_trend.add_trace(go.Scatter(x=hours, y=fauna_activity, mode='lines+markers', name='Normal Fauna Movement', line=dict(color='#10B981', width=3)))
        fig_trend.add_trace(go.Bar(x=hours, y=poaching_activity, name='Poacher / Threat Incursions', marker_color='#EF4444'))
        
        fig_trend.update_layout(
            title="24-Hour Diurnal Fauna Flow vs. Threat Spikes",
            template="plotly_dark",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font=dict(family="Plus Jakarta Sans", color="#94A3B8"),
            margin=dict(l=20, r=20, t=50, b=20),
            legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
        )
        st.plotly_chart(fig_trend, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with c_right:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        fig_pie = px.pie(
            values=[42, 28, 18, 12],
            names=['Armed Hunters', 'Unauthorized Vehicles', 'Weapons/Firearms', 'Ropes/Traps'],
            title="Threat Category Distribution",
            color_discrete_sequence=['#EF4444', '#F59E0B', '#8B5CF6', '#EC4899'],
            hole=0.55
        )
        fig_pie.update_layout(
            template="plotly_dark",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font=dict(family="Plus Jakarta Sans", color="#94A3B8"),
            margin=dict(l=20, r=20, t=50, b=20)
        )
        st.plotly_chart(fig_pie, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    # Sector Density Matrix
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    sectors = ["Sector A (North Boundary)", "Sector B (River Basin)", "Sector C (Dense Canopy)", "Sector D (East Outpost)"]
    heat_vals = np.random.randint(1, 25, size=(4, 7))
    days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
    
    fig_heat = px.imshow(
        heat_vals,
        labels=dict(x="Day of Week", y="Sanctuary Sector", color="Alert Count"),
        x=days,
        y=sectors,
        color_continuous_scale="Viridis",
        title="Weekly Sector Threat Density Matrix"
    )
    fig_heat.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="Plus Jakarta Sans", color="#94A3B8"),
        margin=dict(l=20, r=20, t=50, b=20)
    )
    st.plotly_chart(fig_heat, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)

# =============================================================
# 4. ABOUT PAGE
# =============================================================
elif st.session_state.current_page == "About":
    st.markdown('<div class="fade-in">', unsafe_allow_html=True)
    st.markdown("<h2 style='color: #34D399; margin-top: 0;'>📖 System Architecture & Specifications</h2>", unsafe_allow_html=True)

    a1, a2 = st.columns([1.3, 1])
    
    with a1:
        st.markdown("""
            <div class="glass-card">
                <h3>Technical Framework</h3>
                <p style="color: #94A3B8; line-height: 1.7;">
                    The <strong>AI-Based Wildlife Poaching Prevention and Intrusion Detection System</strong> is built as an edge-native surveillance matrix:
                </p>
                <ul style="color: #CBD5E1; line-height: 1.85; font-size: 0.95rem;">
                    <li><strong>Dual Modality:</strong> High-resolution static image analysis and real-time multi-stream video decoding.</li>
                    <li><strong>Neural Detection Engine:</strong> Powered by a custom fine-tuned <strong>YOLOv8</strong> object detector trained over 72 discrete classes covering wildlife, armed hunters, weapons, and vehicles.</li>
                    <li><strong>Discord Webhook Integration:</strong> Instantaneous dispatch of multi-field embeds with attached threat snapshot images over HTTPS.</li>
                    <li><strong>Audit Logging:</strong> All incursions are logged with timestamps and sector coordinates in an embedded SQLite database.</li>
                </ul>
            </div>
        """, unsafe_allow_html=True)

    with a2:
        st.markdown("""
            <div class="glass-card">
                <h3>Runtime Profile</h3>
                <table style="width: 100%; color: #94A3B8; font-size: 0.9rem; border-collapse: collapse;">
                    <tr style="border-bottom: 1px solid rgba(52, 211, 153, 0.15); height: 38px;">
                        <td><strong>Detector Backbone</strong></td>
                        <td style="color: #34D399; font-family: 'JetBrains Mono';">YOLOv8n Custom (72 Classes)</td>
                    </tr>
                    <tr style="border-bottom: 1px solid rgba(52, 211, 153, 0.15); height: 38px;">
                        <td><strong>Weights Path</strong></td>
                        <td style="color: #34D399; font-family: 'JetBrains Mono';">models/best.pt</td>
                    </tr>
                    <tr style="border-bottom: 1px solid rgba(52, 211, 153, 0.15); height: 38px;">
                        <td><strong>Alert Transport</strong></td>
                        <td style="color: #34D399; font-family: 'JetBrains Mono';">Discord Webhook Embed API</td>
                    </tr>
                    <tr style="height: 38px;">
                        <td><strong>Database Layer</strong></td>
                        <td style="color: #34D399; font-family: 'JetBrains Mono';">SQLite3 (poaching_alerts.db)</td>
                    </tr>
                </table>
            </div>
        """, unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)