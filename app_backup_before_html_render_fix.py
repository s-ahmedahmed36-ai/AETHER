import streamlit as st
import textwrap
import os
import base64
from pathlib import Path

st.set_page_config(
    page_title="AETHER | Earth Intelligence",
    page_icon="🌍",
    layout="wide",
    initial_sidebar_state="expanded"
)

BASE = Path(__file__).resolve().parent
ASSETS = BASE / "assets"


def img64(path):
    if not path.exists():
        return ""
    with open(path, "rb") as f:
        return base64.b64encode(f.read()).decode()


hero_img = img64(ASSETS / "earth_hero.jpg")
veg_img = img64(ASSETS / "vegetation.jpg")
water_img = img64(ASSETS / "water.jpg")
change_img = img64(ASSETS / "change_detection.jpg")
founder_img = img64(ASSETS / "founder.jpg")


# ===================== DESIGN =====================

st.markdown(textwrap.dedent(f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap');

* {{
    font-family: Inter, sans-serif;
}}

.stApp {{
    background: #020b19;
    color: #f3f7ff;
}}

[data-testid="stHeader"] {{
    background: transparent;
}}

[data-testid="stSidebar"] {{
    background: linear-gradient(180deg,#07152b,#09101f);
    border-right: 1px solid rgba(56,189,248,.2);
}}

[data-testid="stSidebar"] * {{
    color: #dce9fa;
}}

.block-container {{
    max-width: 1600px;
    padding-top: 1rem;
    padding-bottom: 2rem;
}}

h1,h2,h3,h4 {{
    color: white !important;
}}

p {{
    color: #b7c9df;
}}

#MainMenu, footer {{
    visibility: hidden;
}}

hr {{
    border-color: rgba(255,255,255,.08);
}}

/* HERO */

.hero {{
    position: relative;
    overflow: hidden;
    min-height: 270px;
    border-radius: 24px;
    padding: 32px;
    margin-bottom: 18px;

    background-image:
        linear-gradient(
            90deg,
            rgba(2,8,20,.96) 0%,
            rgba(3,14,32,.84) 42%,
            rgba(3,14,32,.12) 100%
        ),
        url("data:image/jpeg;base64,{hero_img}");

    background-size: cover;
    background-position: center 48%;

    border: 1px solid rgba(56,189,248,.25);
    box-shadow: 0 15px 40px rgba(0,0,0,.35);
}}

.hero-tag {{
    font-size: 11px;
    color: #67e8f9;
    font-weight: 800;
    letter-spacing: 3px;
}}

.hero-title {{
    font-size: 48px;
    font-weight: 900;
    line-height: 1.1;
    margin-top: 12px;

    background: linear-gradient(90deg,#fff,#67e8f9,#a78bfa);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}}

.hero-description {{
    max-width: 560px;
    font-size: 15px;
    color: #d6e4f5;
    margin-top: 12px;
}}

.hero-motto {{
    margin-top: 18px;
    font-weight: 800;
    letter-spacing: 2px;
    font-size: 18px;
}}

.hero-motto .cyan {{
    color: #22d3ee;
}}
.hero-motto .violet {{
    color: #a78bfa;
}}
.hero-motto .green {{
    color: #4ade80;
}}

.status-pill {{
    display: inline-block;
    border: 1px solid rgba(52,211,153,.35);
    background: rgba(5,35,30,.85);
    padding: 9px 14px;
    border-radius: 30px;
    font-size: 12px;
    color: #a7f3d0;
    font-weight: 700;
}}

/* METRIC CARDS */

.metric {{
    position: relative;
    overflow: hidden;
    min-height: 100px;
    border-radius: 18px;
    padding: 18px;

    background: linear-gradient(
        145deg,
        rgba(10,30,55,.96),
        rgba(4,13,29,.96)
    );

    border: 1px solid rgba(56,189,248,.25);
}}

.metric::after {{
    content: "";
    position: absolute;
    right: -35px;
    bottom: -50px;
    width: 130px;
    height: 130px;
    border-radius: 50%;
    background: radial-gradient(circle,rgba(56,189,248,.15),transparent 70%);
}}

.metric-violet {{
    border-color: rgba(167,139,250,.3);
}}
.metric-green {{
    border-color: rgba(52,211,153,.3);
}}
.metric-orange {{
    border-color: rgba(251,146,60,.3);
}}

.metric-label {{
    font-size: 12px;
    color: #c5d4e7;
    font-weight: 600;
}}

.metric-value {{
    font-size: 28px;
    font-weight: 900;
    margin-top: 5px;
    color: white;
}}

.metric-caption {{
    font-size: 11px;
    color: #91a8c4;
    margin-top: 4px;
}}

/* PANELS */

.panel {{
    border: 1px solid rgba(56,189,248,.23);
    border-radius: 20px;
    padding: 17px;

    background: linear-gradient(
        145deg,
        rgba(8,23,45,.97),
        rgba(3,12,26,.97)
    );

    box-shadow: 0 10px 30px rgba(0,0,0,.18);
}}

.panel-title {{
    font-size: 15px;
    font-weight: 800;
    color: white;
}}

.panel-caption {{
    font-size: 11px;
    color: #8fa9c8;
}}

.earth-image {{
    width: 100%;
    height: 245px;
    object-fit: cover;
    border-radius: 14px;
    margin-top: 12px;
}}

.veg-image {{
    width: 100%;
    height: 160px;
    object-fit: cover;
    border-radius: 13px;
    margin-top: 12px;
}}

.section-heading {{
    font-size: 11px;
    color: #38d9ff;
    font-weight: 800;
    letter-spacing: 2px;
    margin: 12px 0;
}}

/* RISK */

.risk-circle {{
    width: 140px;
    height: 140px;
    border-radius: 50%;
    border: 10px solid #4ade80;
    background: radial-gradient(circle,#06312b,#031522);

    display: flex;
    align-items: center;
    justify-content: center;

    color: #4ade80;
    font-size: 25px;
    font-weight: 900;

    margin: 20px auto;
    box-shadow: 0 0 30px rgba(74,222,128,.15);
}}

.alert-item {{
    padding: 13px;
    border-radius: 12px;
    margin: 10px 0;

    background: rgba(12,28,48,.9);
    border: 1px solid rgba(255,255,255,.06);
}}

.alert-title {{
    font-size: 13px;
    font-weight: 700;
    color: white;
}}

.alert-caption {{
    font-size: 11px;
    color: #93a9c3;
}}

.quick-button {{
    text-align: center;
    padding: 18px 10px;
    border-radius: 15px;
    background: rgba(10,29,52,.95);
    border: 1px solid rgba(56,189,248,.25);
    color: white;
}}

.small-text {{
    color: #8fa9c8;
    font-size: 11px;
}}

[data-testid="stMetric"] {{
    background: rgba(8,23,45,.9);
    border: 1px solid rgba(56,189,248,.2);
    border-radius: 15px;
}}

[data-testid="stFileUploader"] {{
    background: rgba(8,23,45,.85);
    border: 1px dashed rgba(56,189,248,.35);
    border-radius: 16px;
}}

.stButton button {{
    background: linear-gradient(135deg,#0891b2,#2563eb,#7c3aed);
    color: white;
    border: 1px solid rgba(56,189,248,.3);
    border-radius: 12px;
    font-weight: 700;
}}

.stButton button:hover {{
    border-color: #67e8f9;
    box-shadow: 0 0 18px rgba(34,211,238,.25);
}}

</style>
"""), unsafe_allow_html=True)


# ===================== SIDEBAR =====================

with st.sidebar:

    st.markdown(textwrap.dedent("""
    <div style="text-align:center;padding:15px 0 20px">

        <div style="
            font-size:34px;
            font-weight:900;
            letter-spacing:5px;
            color:#22d3ee;">
            AETHER
        </div>

        <div style="
            font-size:11px;
            letter-spacing:4px;
            color:#94b8da;">
            INTELLIGENCE
        </div>

    </div>
    """), unsafe_allow_html=True)

    if (ASSETS / "founder.jpg").exists():
        st.image(str(ASSETS / "founder.jpg"), width=160)

    st.markdown("### ◈ Intelligence Console")
    st.caption("Advanced Earth Observation")

    st.divider()

    st.markdown(textwrap.dedent("""
    <div style="
        padding:15px;
        border-radius:16px;
        background:linear-gradient(140deg,#0c2542,#10162e);
        border:1px solid rgba(56,189,248,.2);
        font-size:13px;">
        <b style="color:#67e8f9">Global Intelligence</b><br><br>
        Satellite imagery, AI and environmental
        intelligence for a better understanding of Earth.
    </div>
    """), unsafe_allow_html=True)

    st.divider()

    st.markdown("**AETHER**")
    st.caption("Earth • AI • Geospatial")


# ===================== TOP HERO =====================

st.markdown(textwrap.dedent(f"""
<div class="hero">

    <div class="hero-tag">
        ADVANCED ENVIRONMENTAL & GEOSPATIAL INTELLIGENCE
    </div>

    <div class="hero-title">
        AETHER
    </div>

    <div style="
        font-size:18px;
        color:#c5d9f3;
        font-weight:700;">
        Advanced Environmental & Geospatial Intelligence
    </div>

    <div class="hero-motto">
        <span class="cyan">Explore</span>
        &nbsp;•&nbsp;
        <span class="violet">Analyze</span>
        &nbsp;•&nbsp;
        <span class="green">Protect</span>
    </div>

    <div class="hero-description">
        Harness satellite data and geospatial intelligence
        to understand environmental change and our planet.
    </div>

</div>
"""), unsafe_allow_html=True)


# ===================== METRICS =====================

c1,c2,c3,c4 = st.columns(4)

with c1:
    st.markdown(textwrap.dedent("""
    <div class="metric">
        <div class="metric-label">🌐 Earth Coverage</div>
        <div class="metric-value">Global</div>
        <div class="metric-caption">Geospatial capabilities</div>
    </div>
    """), unsafe_allow_html=True)

with c2:
    st.markdown(textwrap.dedent("""
    <div class="metric metric-violet">
        <div class="metric-label">📊 Analysis Tools</div>
        <div class="metric-value">Multi-Layer</div>
        <div class="metric-caption">Satellite & spatial analysis</div>
    </div>
    """), unsafe_allow_html=True)

with c3:
    st.markdown(textwrap.dedent("""
    <div class="metric metric-green">
        <div class="metric-label">🌿 Environmental</div>
        <div class="metric-value">Monitoring</div>
        <div class="metric-caption">Vegetation & water tools</div>
    </div>
    """), unsafe_allow_html=True)

with c4:
    st.markdown(textwrap.dedent("""
    <div class="metric metric-orange">
        <div class="metric-label">⚠️ Risk Intelligence</div>
        <div class="metric-value">Enabled</div>
        <div class="metric-caption">Analytical framework</div>
    </div>
    """), unsafe_allow_html=True)


st.write("")


# ===================== MAIN PANELS =====================

col1,col2,col3 = st.columns([1.35,1.15,1])

# EARTH VIEW

with col1:

    st.markdown(textwrap.dedent("""
    <div class="panel">
        <div class="panel-title">🌐 Live Earth View</div>
        <div class="panel-caption">
            Earth observation visual showcase
        </div>
    """), unsafe_allow_html=True)

    if hero_img:
        st.markdown(
            f"""
            <img class="earth-image"
            src="data:image/jpeg;base64,{hero_img}">
            """,
            unsafe_allow_html=True
        )

    st.markdown(textwrap.dedent("""
    <div style="
        margin-top:10px;
        padding:10px;
        background:rgba(9,35,65,.9);
        border-radius:12px;
        color:#67e8f9;
        font-size:12px;">
        🌍 Global View • Illustrative image
    </div>
    </div>
    """), unsafe_allow_html=True)


# VEGETATION

with col2:

    st.markdown(textwrap.dedent("""
    <div class="panel">
        <div class="panel-title">🌿 Vegetation Health (NDVI)</div>
        <div class="panel-caption">
            Vegetation imagery showcase
        </div>
    """), unsafe_allow_html=True)

    if veg_img:
        st.markdown(
            f"""
            <img class="veg-image"
            src="data:image/jpeg;base64,{veg_img}">
            """,
            unsafe_allow_html=True
        )

    st.markdown(textwrap.dedent("""
    <div style="
        font-size:12px;
        color:#4ade80;
        margin-top:12px;">
        Vegetation analysis module
    </div>
    <div style="
        color:#8fa9c8;
        font-size:11px;">
        Upload imagery to calculate real indices.
    </div>
    </div>
    """), unsafe_allow_html=True)


# RISK

with col3:

    st.markdown(textwrap.dedent("""
    <div class="panel">
        <div class="panel-title">🛡️ Risk Intelligence</div>
        <div class="panel-caption">
            Risk assessment framework
        </div>

        <div class="risk-circle">
            AETHER
        </div>

        <div style="
            text-align:center;
            font-size:12px;
            color:#4ade80;">
            Analytical risk engine
        </div>
    </div>
    """), unsafe_allow_html=True)


st.write("")


# ===================== LOWER PANELS =====================

col4,col5,col6 = st.columns([1.15,1.15,1])

# ALERTS

with col4:

    st.markdown(textwrap.dedent("""
    <div class="panel">
        <div class="panel-title">🔔 Recent Alerts</div>
        <div class="panel-caption">
            Illustrative alert panel
        </div>

        <div class="alert-item">
            <div class="alert-title">⚠ Environmental Monitoring</div>
            <div class="alert-caption">
                Alerts become available through analysis.
            </div>
        </div>

        <div class="alert-item">
            <div class="alert-title">🌿 Vegetation Monitoring</div>
            <div class="alert-caption">
                Upload satellite imagery to analyze.
            </div>
        </div>

        <div class="alert-item">
            <div class="alert-title">🌊 Water Analysis</div>
            <div class="alert-caption">
                Water analysis tools available in the platform.
            </div>
        </div>

    </div>
    """), unsafe_allow_html=True)


# PERFORMANCE

with col5:

    st.markdown(textwrap.dedent("""
    <div class="panel">
        <div class="panel-title">📊 System Performance</div>
        <div class="panel-caption">
            System health and diagnostic tools
        </div>
    </div>
    """), unsafe_allow_html=True)

    st.write("")

    st.info("Open System Health to inspect engine status and diagnostics.")


# QUICK ACTIONS

with col6:

    st.markdown(textwrap.dedent("""
    <div class="panel">
        <div class="panel-title">🚀 Quick Actions</div>
        <div class="panel-caption">
            Explore platform tools
        </div>
    </div>
    """), unsafe_allow_html=True)

    st.write("")

    st.markdown("**Satellite Analysis**")
    st.caption("Upload and inspect satellite images.")

    st.markdown("**Change Detection**")
    st.caption("Compare imagery from different dates.")

    st.markdown("**Environmental Reports**")
    st.caption("Explore analytical report tools.")


st.write("")
st.divider()


# ===================== IMAGE UPLOAD =====================

st.markdown(textwrap.dedent("""
<div class="section-heading">
QUICK SATELLITE ANALYSIS
</div>
"""), unsafe_allow_html=True)

st.subheader("Satellite Image Preview")

uploaded = st.file_uploader(
    "Upload GeoTIFF imagery",
    type=["tif","tiff"],
    key="dashboard_upload"
)

if uploaded:

    try:

        import rasterio
        import numpy as np
        from rasterio.io import MemoryFile

        with MemoryFile(uploaded.getvalue()) as memfile:

            with memfile.open() as src:

                a,b,c = st.columns(3)

                a.metric("Bands",src.count)
                b.metric("Width",src.width)
                c.metric("Height",src.height)

                st.write("CRS:",src.crs)
                st.write("Bounds:",src.bounds)

                band = src.read(1).astype("float32")
                band = np.nan_to_num(band)

                low = np.percentile(band,2)
                high = np.percentile(band,98)

                if high > low:
                    preview = np.clip(
                        (band-low)/(high-low),
                        0,1
                    )
                else:
                    preview = np.zeros_like(band)

                st.image(
                    preview,
                    caption="Band 1 Preview",
                    use_container_width=True
                )

    except Exception as e:
        st.error(str(e))


# ===================== FOOTER =====================

st.markdown(textwrap.dedent("""
<div style="
    margin-top:40px;
    padding:25px;
    text-align:center;
    color:#819bb8;
    font-size:11px;
    border-top:1px solid rgba(56,189,248,.15);">

    AETHER • ADVANCED ENVIRONMENTAL & GEOSPATIAL INTELLIGENCE

    <br><br>

    Explore • Analyze • Protect

</div>
"""), unsafe_allow_html=True)