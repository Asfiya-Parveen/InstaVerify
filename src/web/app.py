"""
InstaVerify - Cyber Security Themed Fake Account Detection
ML-Powered Instagram Fake Account Detector
"""

import streamlit as st
import sys
import os
import pandas as pd
import plotly.graph_objects as go
from datetime import datetime
import json
import time

# Add paths
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Import mock scraper
from scrapper.mock_scraper import MockScraper as InstagramScraper
from models.predict import FakeAccountPredictor

# ============================================
# PAGE CONFIGURATION
# ============================================

st.set_page_config(
    page_title="InstaVerify | AI Fake Account Detector",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ============================================
# CUSTOM CSS - CYBER SECURITY THEME WITH ANIMATIONS
# ============================================

st.markdown("""
<style>
    /* Import cyber font */
    @import url('https://fonts.googleapis.com/css2?family=Share+Tech+Mono&display=swap');
    
    /* Main background with animated gradient */
    .stApp {
        background: linear-gradient(135deg, #0a0e27 0%, #1a1f3a 50%, #0a0e27 100%);
        animation: gradientShift 10s ease infinite;
    }
    
    @keyframes gradientShift {
        0% { background: linear-gradient(135deg, #0a0e27 0%, #1a1f3a 50%, #0a0e27 100%); }
        50% { background: linear-gradient(135deg, #0d1130 0%, #1a2040 50%, #0d1130 100%); }
        100% { background: linear-gradient(135deg, #0a0e27 0%, #1a1f3a 50%, #0a0e27 100%); }
    }
    
    /* Glowing text animation */
    @keyframes glow {
        0% { text-shadow: 0 0 5px #00ff88, 0 0 10px #00ff88; }
        100% { text-shadow: 0 0 20px #00ff88, 0 0 30px #00ff88; }
    }
    
    /* Pulse animation for status */
    @keyframes pulse {
        0% { opacity: 0.5; transform: scale(1); }
        100% { opacity: 1; transform: scale(1.05); }
    }
    
    /* Matrix rain effect for header */
    @keyframes matrixRain {
        0% { background-position: 0% 0%; }
        100% { background-position: 0% 100%; }
    }
    
    /* Typing animation for results */
    @keyframes typing {
        from { width: 0; }
        to { width: 100%; }
    }
    
    /* Fade in animation */
    @keyframes fadeInUp {
        from {
            opacity: 0;
            transform: translateY(30px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    /* Glitch effect for headers */
    @keyframes glitch {
        0% { transform: skew(0deg, 0deg); opacity: 1; }
        5% { transform: skew(-2deg, 1deg); opacity: 0.8; }
        10% { transform: skew(0deg, 0deg); opacity: 1; }
        15% { transform: skew(1deg, -1deg); opacity: 0.9; }
        20% { transform: skew(0deg, 0deg); opacity: 1; }
        100% { transform: skew(0deg, 0deg); opacity: 1; }
    }
    
    /* Header styling */
    h1, h2, h3 {
        font-family: 'Share Tech Mono', monospace !important;
        color: #00ff88 !important;
        text-shadow: 0 0 10px rgba(0,255,136,0.5);
    }
    
    h1 {
        animation: glitch 3s infinite;
        font-size: 3rem !important;
    }
    
    /* Card styling with hover effect */
    .cyber-card {
        background: rgba(10, 14, 39, 0.7);
        border: 1px solid #00ff88;
        border-radius: 10px;
        padding: 20px;
        backdrop-filter: blur(10px);
        transition: all 0.3s ease;
        animation: fadeInUp 0.6s ease-out;
    }
    
    .cyber-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 0 30px rgba(0,255,136,0.3);
        border-color: #00ff88;
    }
    
    /* Button styling */
    .stButton > button {
        background: linear-gradient(90deg, #00ff88, #00cc66);
        color: #0a0e27;
        font-family: 'Share Tech Mono', monospace;
        font-weight: bold;
        font-size: 1.1rem;
        border: none;
        border-radius: 5px;
        padding: 10px 30px;
        transition: all 0.3s ease;
        cursor: pointer;
        width: 100%;
    }
    
    .stButton > button:hover {
        transform: scale(1.02);
        box-shadow: 0 0 30px rgba(0,255,136,0.6);
        background: linear-gradient(90deg, #00ff88, #00ff88);
    }
    
    .stButton > button:active {
        transform: scale(0.98);
    }
    
    /* Input field styling */
    .stTextInput > div > div > input {
        background: rgba(10, 14, 39, 0.9);
        border: 2px solid #00ff88;
        color: #00ff88;
        border-radius: 8px;
        font-family: 'Share Tech Mono', monospace;
        font-size: 1rem;
        padding: 12px;
        transition: all 0.3s ease;
    }
    
    .stTextInput > div > div > input:focus {
        box-shadow: 0 0 20px rgba(0,255,136,0.4);
        border-color: #00ff88;
    }
    
    /* Metric styling */
    .stMetric {
        background: rgba(10, 14, 39, 0.6);
        border: 1px solid #00ff88;
        border-radius: 10px;
        padding: 15px;
        transition: all 0.3s ease;
        animation: fadeInUp 0.6s ease-out;
    }
    
    .stMetric:hover {
        transform: scale(1.02);
        box-shadow: 0 0 20px rgba(0,255,136,0.2);
    }
    
    /* Success/Error/Warning boxes */
    .stAlert {
        border-left: 4px solid #00ff88;
        background: rgba(10, 14, 39, 0.9);
        animation: fadeInUp 0.5s ease-out;
    }
    
    /* Expander styling */
    .streamlit-expanderHeader {
        background: rgba(10, 14, 39, 0.8);
        border: 1px solid #00ff88;
        border-radius: 8px;
        color: #00ff88 !important;
        font-family: 'Share Tech Mono', monospace;
    }
    
    /* Divider styling */
    hr {
        border-color: #00ff88;
        margin: 20px 0;
        animation: fadeInUp 0.5s ease-out;
    }
    
    /* Status indicator */
    .status-led {
        display: inline-block;
        width: 12px;
        height: 12px;
        border-radius: 50%;
        background-color: #00ff88;
        box-shadow: 0 0 10px #00ff88;
        animation: pulse 1s infinite;
        margin-right: 8px;
    }
    
    /* Scanning line animation */
    .scan-line {
        position: relative;
        overflow: hidden;
    }
    
    .scan-line::after {
        content: '';
        position: absolute;
        top: 0;
        left: -100%;
        width: 100%;
        height: 100%;
        background: linear-gradient(90deg, transparent, rgba(0,255,136,0.2), transparent);
        animation: scan 2s infinite;
    }
    
    @keyframes scan {
        0% { left: -100%; }
        100% { left: 100%; }
    }
    
    /* Feature list items */
    .feature-item {
        margin: 15px 0;
        padding: 10px;
        border-left: 3px solid #00ff88;
        transition: all 0.3s ease;
        animation: fadeInUp 0.5s ease-out;
    }
    
    .feature-item:hover {
        transform: translateX(5px);
        background: rgba(0,255,136,0.05);
    }
</style>
""", unsafe_allow_html=True)

# ============================================
# INITIALIZE COMPONENTS
# ============================================

@st.cache_resource
def init_components():
    scraper = InstagramScraper()
    predictor = FakeAccountPredictor()
    return scraper, predictor

scraper, predictor = init_components()

# ============================================
# ANIMATED HEADER
# ============================================

st.markdown("""
<div style='text-align: center; padding: 30px 20px;'>
    <div class='scan-line' style='position: relative;'>
        <h1 style='font-size: 3.5rem; margin-bottom: 0; letter-spacing: 5px;'>
            🛡️ INSTAVERIFY
        </h1>
    </div>
    <p style='color: #00ff88; font-family: monospace; font-size: 0.9rem; letter-spacing: 3px; margin-top: 10px;'>
        ██╗  ██╗ █████╗  ██████╗██╗  ██╗███████╗██████╗ 
    </p>
    <p style='color: #888; font-size: 1rem; letter-spacing: 2px;'>
        AI-POWERED FAKE ACCOUNT DETECTION SYSTEM
    </p>
    <div style='margin-top: 15px;'>
        <span class='status-led'></span>
        <span style='color: #00ff88; font-family: monospace;'>SYSTEM ACTIVE</span>
        <span style='color: #444; margin: 0 10px;'>|</span>
        <span style='color: #00ff88; font-family: monospace;'>ML ENGINE v1.0</span>
        <span style='color: #444; margin: 0 10px;'>|</span>
        <span style='color: #00ff88; font-family: monospace;'>91.43% ACCURACY</span>
    </div>
</div>
""", unsafe_allow_html=True)

st.markdown("---")

# ============================================
# THREE COLUMN LAYOUT
# ============================================

col_left, col_center, col_right = st.columns([1.2, 2, 0.8])

# ============================================
# LEFT COLUMN - DETECTION CRITERIA
# ============================================

with col_left:
    st.markdown("""
    <div class='cyber-card'>
        <h3 style='text-align: center; margin-bottom: 20px;'>📊 DETECTION CRITERIA</h3>
        <hr>
    </div>
    """, unsafe_allow_html=True)
    
    # Feature list with animations
    features_data = [
        ("🖼️", "Profile Picture", "95% of real accounts have one", "70% of fake accounts skip"),
        ("🔢", "Numbers in Username", "Real: Few or none", "Fake: Random digits pattern"),
        ("📝", "Full Name Words", "Real: 2-3 meaningful words", "Fake: Often missing/gibberish"),
        ("💬", "Bio Description", "Real: 40-150 chars detailed", "Fake: 0-20 chars empty"),
        ("🔗", "External URL", "Real: Often present", "Fake: Rarely have"),
        ("🔒", "Privacy Status", "Real: 30% private", "Fake: Mostly public"),
        ("📸", "Post Count", "Real: 50-5000 posts", "Fake: 0-15 posts only"),
        ("👥", "Follower Pattern", "Real: Organic growth", "Fake: Unusual spikes"),
        ("⚖️", "Follow Ratio", "Real: 0.5-5.0 balanced", "Fake: <0.1 extreme"),
        ("✅", "Verification", "Real: Sometimes verified", "Fake: Never verified")
    ]
    
    for icon, feature, real, fake in features_data:
        st.markdown(f"""
        <div class='feature-item'>
            <span style='font-size: 1.2rem;'>{icon} <strong style='color: #00ff88;'>{feature}</strong></span>
            <br>
            <span style='color: #00cc66; font-size: 0.7rem;'>✓ {real}</span>
            <br>
            <span style='color: #ff6666; font-size: 0.7rem;'>✗ {fake}</span>
        </div>
        """, unsafe_allow_html=True)

# ============================================
# CENTER COLUMN - MAIN INPUT AREA
# ============================================

with col_center:
    st.markdown("""
    <div class='cyber-card' style='text-align: center;'>
        <h2 style='color: #00ff88;'>🔍 TARGET ACQUISITION</h2>
        <p style='color: #aaa;'>Enter Instagram profile URL or username to initiate forensic analysis</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Input field with animation class
    instagram_input = st.text_input(
        "",
        placeholder="https://www.instagram.com/username/ or @username or username",
        label_visibility="collapsed"
    )
    
    # Analyze button
    col_btn1, col_btn2, col_btn3 = st.columns([1, 2, 1])
    with col_btn2:
        analyze_btn = st.button("🔍 ANALYZE & DETECT", type="primary", use_container_width=True)
    
    # Example profiles section
    with st.expander("📋 QUICK TEST PROFILES"):
        st.markdown("""
        | Profile Type | Example | Expected |
        |-------------|---------|----------|
        | ✅ Legitimate | `cristiano` | REAL |
        | ✅ Business | `nike` | REAL |
        | ⚠️ Suspicious | `user_12345` | FAKE |
        | ⚠️ Bot Pattern | `spam_bot_999` | FAKE |
        """)

# ============================================
# RIGHT COLUMN - SYSTEM STATUS
# ============================================

with col_right:
    st.markdown("""
    <div class='cyber-card' style='text-align: center;'>
        <h3 style='color: #00ff88;'>🖥️ SYSTEM STATUS</h3>
        <hr>
        <div style='text-align: left;'>
            <p><span class='status-led'></span> <span style='color: #00ff88;'>ML ENGINE:</span> <span style='color: #fff;'>ACTIVE</span></p>
            <p><span class='status-led'></span> <span style='color: #00ff88;'>MODEL:</span> <span style='color: #fff;'>Random Forest</span></p>
            <p><span class='status-led'></span> <span style='color: #00ff88;'>ACCURACY:</span> <span style='color: #fff;'>91.43%</span></p>
            <p><span class='status-led'></span> <span style='color: #00ff88;'>TREES:</span> <span style='color: #fff;'>100</span></p>
            <p><span class='status-led'></span> <span style='color: #00ff88;'>THREAT LEVEL:</span> <span style='color: #fff;'>MONITORING</span></p>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    st.markdown("""
    <div class='cyber-card' style='text-align: center;'>
        <h3 style='color: #00ff88;'>📈 PERFORMANCE</h3>
        <hr>
        <div style='text-align: center;'>
            <p style='color: #00ff88; font-size: 2rem; margin: 0;'>91.43%</p>
            <p style='color: #888;'>Overall Accuracy</p>
            <hr style='margin: 10px 0;'>
            <p><span style='color: #00ff88;'>Precision:</span> 93%</p>
            <p><span style='color: #00ff88;'>Recall:</span> 90%</p>
            <p><span style='color: #00ff88;'>F1-Score:</span> 91%</p>
        </div>
    </div>
    """, unsafe_allow_html=True)

# ============================================
# FOOTER
# ============================================

st.markdown("---")

# ============================================
# ANALYSIS AND RESULTS
# ============================================

if analyze_btn and instagram_input:
    
    # Loading animation placeholder
    with st.spinner("🕵️ INITIATING FORENSIC SCAN... Analyzing profile patterns..."):
        time.sleep(1)
        
        # Get OSINT data from scraper
        profile_data = scraper.get_profile_data(instagram_input)
        
        if profile_data:
            # Make prediction
            result = predictor.predict(profile_data)
            
            # RESULTS SECTION
            st.markdown("""
            <div style='text-align: center; margin: 30px 0 20px 0;'>
                <h2 style='color: #00ff88;'>📋 FORENSIC ANALYSIS REPORT</h2>
                <p style='color: #888; font-family: monospace;'>TARGET: @{}</p>
            </div>
            """.format(profile_data.get('username', instagram_input)), unsafe_allow_html=True)
            
            # VERDICT SECTION
            col_r1, col_r2, col_r3 = st.columns([1, 2, 1])
            
            with col_r2:
                if result['verdict'] == 'FAKE':
                    st.markdown("""
                    <div style='background: rgba(255,0,0,0.15); border: 2px solid #ff0000; border-radius: 15px; padding: 25px; text-align: center; animation: fadeInUp 0.5s ease-out;'>
                        <h1 style='color: #ff0000; margin: 0; font-size: 2rem;'>⛔ FAKE ACCOUNT DETECTED</h1>
                        <p style='color: #ff8888;'>High probability of fraudulent activity</p>
                        <hr style='border-color: #ff0000;'>
                        <p style='color: #fff;'><strong>Risk Score:</strong> {}%</p>
                        <p style='color: #fff;'><strong>Confidence Level:</strong> {}%</p>
                    </div>
                    """.format(result['risk_score'], result['confidence']), unsafe_allow_html=True)
                else:
                    st.markdown("""
                    <div style='background: rgba(0,255,136,0.1); border: 2px solid #00ff88; border-radius: 15px; padding: 25px; text-align: center; animation: fadeInUp 0.5s ease-out;'>
                        <h1 style='color: #00ff88; margin: 0; font-size: 2rem;'>✅ LEGITIMATE ACCOUNT</h1>
                        <p style='color: #88ff88;'>No significant threat indicators detected</p>
                        <hr style='border-color: #00ff88;'>
                        <p style='color: #fff;'><strong>Risk Score:</strong> {}%</p>
                        <p style='color: #fff;'><strong>Confidence Level:</strong> {}%</p>
                    </div>
                    """.format(result['risk_score'], result['confidence']), unsafe_allow_html=True)
            
            # RISK GAUGE
            st.markdown("---")
            st.markdown("<h3 style='text-align: center;'>📊 THREAT ASSESSMENT METER</h3>", unsafe_allow_html=True)
            
            fig = go.Figure(go.Indicator(
                mode="gauge+number+delta",
                value=result['risk_score'],
                domain={'x': [0, 1], 'y': [0, 1]},
                title={'text': "Risk Level", 'font': {'color': '#00ff88', 'size': 24}},
                delta={'reference': 50, 'increasing': {'color': 'red'}, 'decreasing': {'color': 'green'}},
                gauge={
                    'axis': {'range': [0, 100], 'tickcolor': '#00ff88', 'tickfont': {'color': '#00ff88'}},
                    'bar': {'color': '#00ff88'},
                    'bgcolor': '#0a0e27',
                    'borderwidth': 2,
                    'bordercolor': '#00ff88',
                    'steps': [
                        {'range': [0, 30], 'color': 'rgba(0,255,136,0.3)'},
                        {'range': [30, 60], 'color': 'rgba(255,255,0,0.3)'},
                        {'range': [60, 100], 'color': 'rgba(255,0,0,0.3)'}
                    ],
                    'threshold': {
                        'line': {'color': '#ff0000', 'width': 4},
                        'thickness': 0.75,
                        'value': result['risk_score']
                    }
                }
            ))
            fig.update_layout(height=300, margin=dict(l=30, r=30, t=50, b=30), paper_bgcolor='rgba(0,0,0,0)', font={'color': '#00ff88'})
            st.plotly_chart(fig, use_container_width=True)
            
            # THREAT INDICATORS
            st.markdown("---")
            st.markdown("<h3 style='text-align: center;'>🚨 THREAT INDICATORS</h3>", unsafe_allow_html=True)
            
            red_flags = []
            
            if profile_data.get('has_profile_pic', 1) == 0:
                red_flags.append(("HIGH", "Missing Profile Picture", "95% of legitimate accounts have profile pictures"))
            
            if profile_data.get('bio_length', 0) < 20:
                red_flags.append(("MEDIUM", "Insufficient Bio Data", "Legitimate accounts typically have detailed bios"))
            
            follower_ratio = profile_data.get('follower_ratio', 1)
            if follower_ratio < 0.1:
                red_flags.append(("HIGH", "Abnormal Following Pattern", f"Mass following behavior detected (ratio: {follower_ratio:.2f})"))
            
            if profile_data.get('posts', 0) < 10 and profile_data.get('followers', 0) > 1000:
                red_flags.append(("HIGH", "Engagement Anomaly", "Very low post count with unusually high followers"))
            
            if profile_data.get('username_has_numbers', 0) == 1:
                red_flags.append(("LOW", "Random Username Pattern", "Contains numerical characters - common in auto-generated accounts"))
            
            if red_flags:
                for severity, title, desc in red_flags:
                    if severity == "HIGH":
                        st.markdown(f"""
                        <div style='background: rgba(255,0,0,0.1); border-left: 4px solid #ff0000; padding: 12px; margin: 10px 0; border-radius: 5px; animation: fadeInUp 0.3s ease-out;'>
                            <span style='color: #ff0000; font-weight: bold;'>🔴 [{severity}] {title}</span>
                            <br>
                            <span style='color: #aaa; font-size: 0.85rem;'>{desc}</span>
                        </div>
                        """, unsafe_allow_html=True)
                    elif severity == "MEDIUM":
                        st.markdown(f"""
                        <div style='background: rgba(255,255,0,0.1); border-left: 4px solid #ffff00; padding: 12px; margin: 10px 0; border-radius: 5px; animation: fadeInUp 0.3s ease-out;'>
                            <span style='color: #ffff00; font-weight: bold;'>🟡 [{severity}] {title}</span>
                            <br>
                            <span style='color: #aaa; font-size: 0.85rem;'>{desc}</span>
                        </div>
                        """, unsafe_allow_html=True)
                    else:
                        st.markdown(f"""
                        <div style='background: rgba(0,255,136,0.05); border-left: 4px solid #00ff88; padding: 12px; margin: 10px 0; border-radius: 5px; animation: fadeInUp 0.3s ease-out;'>
                            <span style='color: #00ff88; font-weight: bold;'>🟢 [{severity}] {title}</span>
                            <br>
                            <span style='color: #aaa; font-size: 0.85rem;'>{desc}</span>
                        </div>
                        """, unsafe_allow_html=True)
            else:
                st.success("✅ No significant threat indicators detected")
            
            # FEATURE IMPORTANCE
            st.markdown("---")
            st.markdown("<h3 style='text-align: center;'>📊 AI DECISION FACTORS</h3>", unsafe_allow_html=True)
            
            st.markdown("""
            <div class='cyber-card'>
                <p style='color: #00ff88;'>Based on Random Forest analysis, these features had highest impact:</p>
                <ul style='color: #fff;'>
                    <li><strong style='color: #00ff88;'>Post Count (28.1%)</strong> - Fake accounts rarely post content</li>
                    <li><strong style='color: #00ff88;'>Follower Pattern (25.1%)</strong> - Unusual growth indicates bots</li>
                    <li><strong style='color: #00ff88;'>Username Structure (13.5%)</strong> - Random numbers = auto-generated</li>
                    <li><strong style='color: #00ff88;'>Profile Completeness (10.2%)</strong> - Missing photos = suspicious</li>
                    <li><strong style='color: #00ff88;'>Bio Information (9.0%)</strong> - Empty bios are red flags</li>
                </ul>
            </div>
            """, unsafe_allow_html=True)
            
            # DOWNLOAD SECTION
            st.markdown("---")
            st.markdown("<h3 style='text-align: center;'>📎 EXPORT INVESTIGATION REPORT</h3>", unsafe_allow_html=True)
            
            col_d1, col_d2, col_d3 = st.columns(3)
            
            # Report data (without followers/following/posts/ratio/bio)
            report_data = {
                'investigation_id': datetime.now().strftime("%Y%m%d_%H%M%S"),
                'timestamp': datetime.now().isoformat(),
                'target_username': profile_data.get('username', instagram_input),
                'verdict': result['verdict'],
                'risk_score': result['risk_score'],
                'confidence': result['confidence'],
                'threat_level': "HIGH" if result['risk_score'] > 60 else "MEDIUM" if result['risk_score'] > 30 else "LOW",
                'model_accuracy': "91.43%",
                'analysis_complete': "True"
            }
            
            df_report = pd.DataFrame([report_data])
            
            # CSV Download
            with col_d1:
                csv = df_report.to_csv(index=False)
                st.download_button(
                    label="📥 CSV Report",
                    data=csv,
                    file_name=f"instaverify_report_{report_data['investigation_id']}.csv",
                    mime="text/csv",
                    use_container_width=True
                )
            
            # JSON Download
            with col_d2:
                json_str = json.dumps(report_data, indent=2)
                st.download_button(
                    label="📋 JSON Report",
                    data=json_str,
                    file_name=f"instaverify_report_{report_data['investigation_id']}.json",
                    mime="application/json",
                    use_container_width=True
                )
            
            # TXT Download
            with col_d3:
                txt_content = f"""
╔══════════════════════════════════════════════════════════════════╗
║                    INSTAVERIFY - FORENSIC REPORT                 ║
╚══════════════════════════════════════════════════════════════════╝

Investigation ID: {report_data['investigation_id']}
Timestamp: {report_data['timestamp']}
Target: @{report_data['target_username']}

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

VERDICT: {report_data['verdict']}
Risk Score: {report_data['risk_score']}%
Confidence: {report_data['confidence']}%
Threat Level: {report_data['threat_level']}

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

MODEL INFORMATION:
- Algorithm: Random Forest Classifier
- Accuracy: {report_data['model_accuracy']}
- Training Data: 696 Instagram accounts
- Features Analyzed: 11
- Decision Trees: 100

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

TOP THREAT INDICATORS:
- Low post counts (28% importance)
- Unusual follower patterns (25% importance)
- Random username structures (13.5% importance)
- Missing profile information (10.2% importance)

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

╔══════════════════════════════════════════════════════════════════╗
║                    END OF FORENSIC REPORT                        ║
╚══════════════════════════════════════════════════════════════════╝
"""
                st.download_button(
                    label="📄 TXT Report",
                    data=txt_content,
                    file_name=f"instaverify_report_{report_data['investigation_id']}.txt",
                    mime="text/plain",
                    use_container_width=True
                )
            
            # Mock data note
            if profile_data.get('is_mock'):
                st.info("🔐 **Demonstration Mode:** Threat intelligence simulated for educational purposes. ML model validated on 696 real Instagram accounts with 91.43% accuracy.")
            
        else:
            st.error("❌ Investigation failed: Unable to retrieve profile data. Please verify the username and try again.")

# ============================================
# FOOTER
# ============================================

st.markdown("""
<div style='text-align: center; color: #444; padding: 30px 20px 20px 20px; margin-top: 20px; border-top: 1px solid #00ff88;'>
    <p style='color: #00ff88; font-family: monospace;'>🛡️ INSTAVERIFY | CYBER SECURITY INTELLIGENCE</p>
    <p style='color: #555; font-size: 0.7rem;'>ML Model: Random Forest | Accuracy: 91.43% | Trained on 696 Real Instagram Accounts</p>
</div>
""", unsafe_allow_html=True)