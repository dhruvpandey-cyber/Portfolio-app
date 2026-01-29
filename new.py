import streamlit as st
import base64
from datetime import datetime
import streamlit.components.v1 as components


# ================= PAGE CONFIG =================
st.set_page_config(
    page_title="Dhruv Pandey | Python AI Developer",
    page_icon="🚀",
    layout="wide",
)

# ================= UTILS =================
def get_base64_image(path):
    """Returns base64 string or a transparent pixel if file is missing."""
    try:
        with open(path, "rb") as img:
            return base64.b64encode(img.read()).decode()
    except Exception:
        # Return a 1x1 transparent base64 pixel as a fallback
        return "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mNkYAAAAAYAAjCB0C8AAAAASUVORK5CYII="

# ================= LOAD ASSETS =================
img_bus = get_base64_image("unnamed.png")      
img_att = get_base64_image("atttttt.jpg")      
img_algo = get_base64_image("algorithm.jpg")
img_pro = get_base64_image("assets/pro.png") 

# ================= PROFESSIONAL STYLES =================
st.markdown(f"""
<style>
    @import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;700&family=Space+Grotesk:wght@300;500;700&display=swap');

    html {{ scroll-behavior: smooth; }}
    .stApp {{ background-color: #050505; color: #ffffff; font-family: 'Inter', sans-serif; }}
    .highlight {{ color: #00ff88; text-shadow: 0 0 20px rgba(0, 255, 136, 0.4); }}
    .section-header {{ border-left: 4px solid #00ff88; padding-left: 20px; margin-top: 50px; margin-bottom: 30px; font-family: 'Space Grotesk', sans-serif; }}
    
    .hero-title {{ font-family: 'Space Grotesk', sans-serif; font-size: 60px; line-height: 1.1; font-weight: 700; text-transform: uppercase; }}
    .status-card {{ background: rgba(255, 255, 255, 0.03); border: 1px solid rgba(255, 255, 255, 0.1); border-radius: 24px; padding: 40px; backdrop-filter: blur(10px); }}
    .status-badge {{ display: inline-block; padding: 5px 15px; border-radius: 50px; font-size: 12px; font-weight: bold; background: rgba(0, 255, 136, 0.1); color: #00ff88; border: 1px solid #00ff88; }}

    /* Project Scroll Styles */
    .scroll-container {{ width: 100%; overflow: hidden; padding: 20px 0; }}
    .scroll-track {{ display: flex; width: calc(350px * 6); animation: scroll 30s linear infinite; }}
    .scroll-track:hover {{ animation-play-state: paused; }}
    @keyframes scroll {{ 
        0% {{ transform: translateX(0); }} 
        100% {{ transform: translateX(calc(-350px * 3)); }} 
    }}
    .project-card-scroll {{ width: 330px; margin: 0 10px; background: #0f0f0f; border: 1px solid #1a1a1a; border-radius: 16px; flex-shrink: 0; overflow: hidden; }}

    /* Tech Stack Cards */
    .tech-card {{ background: rgba(255, 255, 255, 0.03); border: 1px solid rgba(255, 255, 255, 0.1); border-radius: 16px; padding: 25px; transition: 0.3s; height: 100%; }}
    .tech-card:hover {{ border-color: #00ff88; background: rgba(0, 255, 136, 0.05); }}
    .exp-item {{ display: flex; justify-content: space-between; background: rgba(255, 255, 255, 0.05); padding: 10px 15px; border-radius: 8px; margin-bottom: 8px; }}
    .perc {{ color: #00ff88; font-weight: bold; }}

    /* GitHub Badge Styles */
    .gh-badge {{ display: inline-flex; align-items: center; background: #161616; padding: 8px 15px; border-radius: 50px; border: 1px solid #333; margin-right: 10px; color: white; text-decoration: none; }}
    .count-circle {{ background: #00ff88; color: black; border-radius: 50%; width: 20px; height: 20px; display: flex; align-items: center; justify-content: center; font-size: 10px; font-weight: bold; margin-left: 8px; }}

    .terminal-box {{ background: #0a0a0a; border: 1px solid #1a1a1a; border-radius: 12px; padding: 20px; margin-bottom: 15px; }}
    .clock-text {{ font-size: 2rem; font-weight: bold; color: #00ff88; }}
</style>
""", unsafe_allow_html=True)

# ================= TOP NAVIGATION =================
st.markdown("""
<div style="display: flex; justify-content: space-between; align-items: center; padding: 20px 5%;">
    <h2 style="font-family: 'Space Grotesk'; margin:0;">DHRUV<span style="color:#00ff88">.DEV</span></h2>
    <div style="display: flex; gap: 30px;">
        <a href="#home" style="color:#888; text-decoration:none;">ABOUT</a>
        <a href="#expertise" style="color:#888; text-decoration:none;">EXPERTISE</a>
        <a href="#projects" style="color:#888; text-decoration:none;">PROJECTS</a>
        <a href="#hub" style="color:#888; text-decoration:none;">CONNECT</a>
    </div>
</div>
""", unsafe_allow_html=True)

# ================= HERO SECTION =================
st.markdown('<div id="home" style="padding: 60px 5% 50px 5%;">', unsafe_allow_html=True)
col1, col2 = st.columns([1.5, 1])

with col1:
    st.markdown('<span class="status-badge">● Full Stack • AI Developer</span>', unsafe_allow_html=True)
    st.markdown("""
        <div class="hero-title">Building Clean, <br>Fast <span class="highlight">Web Experiences.</span></div>
        <p style="font-size: 1.1rem; color: #888; max-width: 600px; margin-top: 20px;">
            Specializing in scalable AI applications. Transforming complex data into 
            seamless user interfaces using Python, Streamlit, and Django.
        </p>
    """, unsafe_allow_html=True)
    
    st.markdown(f"""
    <div style="display: flex; align-items: center; margin-top: 20px;">
        <a href="#" class="gh-badge">
            <span>🐙 Repos</span>
            <div class="count-circle">30</div>
        </a>
        <a href="#" class="gh-badge">
            <img src="data:image/png;base64,{img_pro}" style="width:20px; border-radius:50%; margin-right:8px;">
            <span>Profile</span>
        </a>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
        <div class="status-card">
            <div style="display: flex; align-items: center; gap: 20px; margin-bottom: 30px;">
                <img src="data:image/png;base64,{img_pro}" style="width: 70px; height: 70px; border-radius: 12px; border: 2px solid #00ff88; object-fit: cover;">
                <div>
                    <h3 style="margin:0;">Dhruv Pandey</h3>
                    <p style="margin:0; color: #666; font-size:0.9rem;">Full-Stack AI Developer</p>
                </div>
            </div>
            <div style="display: flex; gap: 10px; justify-content: space-between;">
                <div style="background: rgba(255,255,255,0.05); padding: 10px; border-radius: 8px; flex:1; text-align:center;">
                    <small style="color:#666">Focus</small><br><b>AI Apps</b>
                </div>
                <div style="background: rgba(255,255,255,0.05); padding: 10px; border-radius: 8px; flex:1; text-align:center;">
                    <small style="color:#666">Status</small><br><b style="color:#00ff88">Available</b>
                </div>
            </div>
        </div>
    """, unsafe_allow_html=True)
st.markdown('</div>', unsafe_allow_html=True)

# ================= TECHNICAL EXPERTISE =================
st.markdown('<div id="expertise" class="section-header"><h1>Technical_Expertise</h1></div>', unsafe_allow_html=True)
c1, c2, c3 = st.columns([2, 1, 1])

with c1:
    st.markdown("""
    <div class="tech-card">
        <p style="color:#00ff88; font-size: 0.7rem; letter-spacing: 2px;">DEVELOPMENT STACK</p>
        <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 15px; margin-top:15px;">
            <div class="exp-item"><span>Python</span><span class="perc">95%</span></div>
            <div class="exp-item"><span>AI Models</span><span class="perc">94%</span></div>
            <div class="exp-item"><span>Streamlit</span><span class="perc">92%</span></div>
            <div class="exp-item"><span>Django</span><span class="perc">88%</span></div>
        </div>
    </div>
    """, unsafe_allow_html=True)

with c2:
    st.markdown("""
    <div class="tech-card">
        <p style="color:#00ff88; font-size: 0.7rem; letter-spacing: 2px;">BACKEND</p>
        <div style="margin-top:15px;">
            <div class="exp-item"><span>SQL</span><span class="perc">88%</span></div>
            <div class="exp-item"><span>APIs</span><span class="perc">85%</span></div>
        </div>
    </div>
    """, unsafe_allow_html=True)

with c3:
    st.markdown("""
    <div class="tech-card" style="background: linear-gradient(135deg, #00ff88 0%, #008f5d 100%); color: black;">
        <h3 style="margin:0;">Certified</h3>
        <p style="font-size:0.8rem;">Python AI • 2024</p>
        <p style="font-size:0.7rem; margin-top:20px; font-weight: bold;">CORE: DJANGO | SQL | AI</p>
    </div>
    """, unsafe_allow_html=True)

# ================= FEATURED PROJECTS =================
import streamlit as st

# 1. CSS Styles: This defines how the classes in your HTML behave
st.markdown("""
<style>
    /* Import the font used in your inline styles */
    @import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;700&display=swap');

    /* container for the scrolling area */
    .scroll-container {
        width: 100%;
        overflow: hidden;
        mask-image: linear-gradient(to right, transparent, black 10%, black 90%, transparent);
        -webkit-mask-image: linear-gradient(to right, transparent, black 10%, black 90%, transparent);
    }

    /* The track that moves */
    .scroll-track {
        display: flex;
        gap: 20px;
        width: max-content;
        animation: scroll 20s linear infinite;
    }

    /* Pause animation on hover for better UX */
    .scroll-track:hover {
        animation-play-state: paused;
    }

    /* Card styling based on your structure */
    .project-card-scroll {
        min-width: 280px;
        background: #0e0e0e;
        border: 1px solid #333;
        border-radius: 12px;
        overflow: hidden;
        transition: transform 0.3s ease;
    }

    .project-card-scroll:hover {
        transform: translateY(-5px);
        border-color: #00ff88;
    }

    .status-badge {
        background: rgba(0, 255, 136, 0.1);
        color: #00ff88;
        padding: 4px 8px;
        border-radius: 4px;
        border: 1px solid rgba(0, 255, 136, 0.2);
    }

    /* The animation keyframes */
    @keyframes scroll {
        0% { transform: translateX(0); }
        100% { transform: translateX(-50%); } /* Moves halfway because list is doubled */
    }
</style>
""", unsafe_allow_html=True)

# ---------------- YOUR ORIGINAL LOGIC BELOW ----------------

import streamlit as st

# 1. CSS Styles
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;700&display=swap');

    .scroll-container {
        width: 100%;
        overflow: hidden;
        mask-image: linear-gradient(to right, transparent, black 10%, black 90%, transparent);
        -webkit-mask-image: linear-gradient(to right, transparent, black 10%, black 90%, transparent);
    }

    .scroll-track {
        display: flex;
        gap: 20px;
        width: max-content;
        animation: scroll 20s linear infinite;
    }

    .scroll-track:hover {
        animation-play-state: paused;
    }

    .project-card-scroll {
        min-width: 280px;
        background: #0e0e0e;
        border: 1px solid #333;
        border-radius: 12px;
        overflow: hidden;
        transition: transform 0.3s ease;
    }

    .project-card-scroll:hover {
        transform: translateY(-5px);
        border-color: #00ff88;
    }

    .status-badge {
        background: rgba(0, 255, 136, 0.1);
        color: #00ff88;
        padding: 4px 8px;
        border-radius: 4px;
        border: 1px solid rgba(0, 255, 136, 0.2);
    }

    @keyframes scroll {
        0% { transform: translateX(0); }
        100% { transform: translateX(-50%); }
    }
</style>
""", unsafe_allow_html=True)

import streamlit as st

# 1. CSS Styles
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;700&display=swap');

    .scroll-container {
        width: 100%;
        overflow: hidden;
        mask-image: linear-gradient(to right, transparent, black 10%, black 90%, transparent);
        -webkit-mask-image: linear-gradient(to right, transparent, black 10%, black 90%, transparent);
    }

    .scroll-track {
        display: flex;
        gap: 20px;
        width: max-content;
        animation: scroll 20s linear infinite;
    }

    .scroll-track:hover {
        animation-play-state: paused;
    }

    .project-card-scroll {
        min-width: 280px;
        background: #0e0e0e;
        border: 1px solid #333;
        border-radius: 12px;
        overflow: hidden;
        transition: transform 0.3s ease;
    }

    .project-card-scroll:hover {
        transform: translateY(-5px);
        border-color: #00ff88;
    }

    .status-badge {
        background: rgba(0, 255, 136, 0.1);
        color: #00ff88;
        padding: 4px 8px;
        border-radius: 4px;
        border: 1px solid rgba(0, 255, 136, 0.2);
    }

    @keyframes scroll {
        0% { transform: translateX(0); }
        100% { transform: translateX(-50%); }
    }
</style>
""", unsafe_allow_html=True)

# 2. Content
st.markdown('<div id="projects" class="section-header"><h1>Featured_Projects</h1></div>', unsafe_allow_html=True)

# --- UPDATE 1: ADDED "link" TO EACH PROJECT ---
project_list = [
    {
        "name": "Bus Tracking", 
        "tag": "NEW", 
        "desc": "Real-time tracking with map integration.", 
        "link": "https://www.google.com"  # <--- REPLACE WITH YOUR ACTUAL URL
    },
    {
        "name": "Attendance System", 
        "tag": "LATEST", 
        "desc": "Face authentication secure logging.", 
        "link": "https://streamlit.io"    # <--- REPLACE WITH YOUR ACTUAL URL
    },
    {
        "name": "Algo Analyzer", 
        "tag": "2024", 
        "desc": "Visualization of data structures.", 
        "link": "https://github.com"      # <--- REPLACE WITH YOUR ACTUAL URL
    }
]

cards_html = ""

# --- UPDATE 2: ADDED href AND target="_blank" BELOW ---
for p in (project_list + project_list):
    cards_html += f"""
<div class="project-card-scroll">
    <div style="height: 120px; background: #111; display: flex; align-items: center; justify-content: center; border-bottom: 1px solid #222;">
       <span style="font-size: 40px;">💻</span>
    </div>
    <div style="padding: 20px;">
        <span class="status-badge" style="font-size:10px; margin-bottom:10px; display:inline-block;">{p['tag']}</span>
        <h3 style="margin:10px 0 5px 0; color:white; font-family: 'Space Grotesk', sans-serif; font-size: 1.2rem;">{p['name']}</h3>
        <p style="color:#888; font-size:12px; height:40px; margin:0; line-height: 1.4;">{p['desc']}</p>
        <div style="display:flex; gap:10px; margin-top:20px;">
            <a href="{p['link']}" target="_blank" style="flex:1; background:#00ff88; color:black; text-align:center; padding:8px; border-radius:6px; font-weight:bold; text-decoration:none; font-size:12px; transition: 0.3s;">Demo</a>
            <a href="#" style="padding: 8px 12px; border-radius:6px; border:1px solid #333; color:#888; text-decoration:none; display: flex; align-items: center; justify-content:center;">🐙</a>
        </div>
    </div>
</div>
"""

st.markdown(f"""
<div class="scroll-container">
    <div class="scroll-track">
        {cards_html}
    </div>
</div>
""", unsafe_allow_html=True)


# ================= CONNECT HUB =================
st.markdown('<div id="hub" class="section-header"><h1>Connect_Hub</h1></div>', unsafe_allow_html=True)
cl, cr = st.columns([1, 2])

with cl:
    t = datetime.now().strftime("%I:%M:%S %p")
    st.markdown(f"""
    <div class="terminal-box">
        <p style="color:#666; margin-bottom:0;">Local Time (India)</p>
        <div class="clock-text">{t}</div>
    </div>
    <div class="terminal-box">
        <p style="color:#00ff88; font-size:0.8rem;">● status: ACTIVE</p>
        <p style="color:#888; font-size:0.8rem;">> origin: Port_443</p>
    </div>
    """, unsafe_allow_html=True)

with cr:
    with st.form("contact"):
        st.text_input("NAME")
        st.text_input("EMAIL")
        st.text_area("MESSAGE")
        if st.form_submit_button("DRAG TO SHIP"):
            st.success("TRANSMISSION SUCCESSFUL")

# ================= FOOTER =================
st.markdown("""
<div style="text-align:center; border-top: 1px solid #1a1a1a; padding: 40px; margin-top: 50px; color:#444; font-size:0.8rem; font-family: 'Inter';">
    © 2026 Dhruv Pandey • Python | AI | Full-Stack
</div>
""", unsafe_allow_html=True)