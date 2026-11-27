import streamlit as st
import importlib
from datetime import datetime

st.set_page_config(
    page_title="AETHER | Intelligence",
    page_icon="ðŸŒ",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap');

:root {
    --cyan: #22d3ee;
    --blue: #60a5fa;
    --violet: #a78bfa;
    --green: #34d399;
    --amber: #fbbf24;
    --pink: #f472b6;
}

.stApp {
    background:
        radial-gradient(ellipse at 5% 5%, rgba(34,211,238,.12), transparent 35%),
        radial-gradient(ellipse at 95% 15%, rgba(167,139,250,.12), transparent 30%),
        radial-gradient(ellipse at 75% 95%, rgba(52,211,153,.08), transparent 35%),
        linear-gradient(135deg,#07111f,#0a1424 55%,#101528);
    color: #edf5ff;
    font-family: Inter, sans-serif;
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg,#080f1d,#101a30 55%,#111827);
    border-right: 1px solid rgba(96,165,250,.2);
}

[data-testid="stSidebar"] * {
    color: #dceaff !important;
}

h1,h2,h3,h4 {
    color: #eff8ff !important;
    font-weight: 800 !important;
    letter-spacing: -.5px;
}

p, label {
    color: #c1d2e5;
}

[data-testid="stMetric"] {
    background: linear-gradient(145deg,rgba(19,38,64,.95),rgba(13,24,43,.95));
    border: 1px solid rgba(96,165,250,.22);
    border-radius: 18px;
    padding: 20px;
    box-shadow: 0 12px 35px rgba(0,0,0,.22);
    transition: .3s ease;
}

[data-testid="stMetric"]:hover {
    transform: translateY(-4px);
    border-color: rgba(34,211,238,.5);
    box-shadow: 0 12px 30px rgba(34,211,238,.08);
}

[data-testid="stMetricLabel"] {
    color: #9db9d5 !important;
}

[data-testid="stMetricValue"] {
    color: #22d3ee !important;
    font-weight: 800 !important;
}

[data-testid="stHorizontalBlock"] [data-testid="stMetric"] {
    position: relative;
    overflow: hidden;
}

.stButton > button {
    background: linear-gradient(135deg,#0891b2,#2563eb,#7c3aed);
    color: white !important;
    border: 1px solid rgba(255,255,255,.12);
    border-radius: 12px;
    padding: .65rem 1.3rem;
    font-weight: 700;
    transition: all .25s ease;
}

.stButton > button:hover {
    transform: translateY(-2px);
    box-shadow: 0 8px 24px rgba(59,130,246,.3);
    border-color: rgba(255,255,255,.25);
}

[data-testid="stVerticalBlockBorderWrapper"] {
    background: rgba(15,28,47,.45);
    border: 1px solid rgba(96,165,250,.18);
    border-radius: 18px;
}

[data-testid="stExpander"] {
    border: 1px solid rgba(167,139,250,.2);
    border-radius: 14px;
    background: rgba(14,24,40,.5);
}

.stSlider, .stNumberInput {
    padding-top: 8px;
}

hr {
    border-color: rgba(96,165,250,.18);
}

.hero {
    position: relative;
    overflow: hidden;
    padding: 36px;
    background:
        radial-gradient(circle at 85% 20%,rgba(167,139,250,.18),transparent 35%),
        radial-gradient(circle at 15% 90%,rgba(34,211,238,.14),transparent 40%),
        linear-gradient(125deg,#10243c,#10182c 55%,#1a1733);
    border: 1px solid rgba(96,165,250,.25);
    border-radius: 24px;
    margin-bottom: 25px;
    box-shadow: 0 15px 50px rgba(0,0,0,.2);
}

.hero-title {
    font-size: 56px;
    font-weight: 900;
    letter-spacing: 6px;
    background: linear-gradient(90deg,#22d3ee,#60a5fa,#a78bfa,#34d399);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.hero-sub {
    font-size: 17px;
    color: #bdd6ee;
}

.tag {
    display: inline-block;
    background: linear-gradient(90deg,rgba(34,211,238,.12),rgba(167,139,250,.12));
    border: 1px solid rgba(34,211,238,.25);
    border-radius: 30px;
    padding: 7px 14px;
    color: #67e8f9;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 1px;
}

.section-card {
    background:
        linear-gradient(145deg,rgba(20,39,65,.9),rgba(12,22,39,.95));
    border: 1px solid rgba(167,139,250,.2);
    border-radius: 20px;
    padding: 24px;
    min-height: 155px;
    box-shadow: 0 10px 30px rgba(0,0,0,.15);
    transition: .25s ease;
}

.section-card:hover {
    transform: translateY(-3px);
    border-color: rgba(34,211,238,.35);
}

.section-card h3 {
    color: #67e8f9 !important;
}

[data-testid="stTabs"] button {
    color: #cbd5e1;
}

[data-testid="stTabs"] button[aria-selected="true"] {
    color: #22d3ee !important;
}

[data-testid="stAlert"] {
    border-radius: 14px;
}

footer {
    visibility: hidden;
}

#MainMenu {
    visibility: hidden;
}
</style>
""", unsafe_allow_html=True)

# HEADER
st.markdown("""
<div class="hero">
    <div class="tag">EARTH OBSERVATION â€¢ AI SYSTEM</div>
    <div class="hero-title">AETHER</div>
    <div class="hero-sub">
        Advanced Environmental & Geospatial Intelligence
    </div>
    <p>
        AI-powered environmental monitoring, geospatial analysis,
        risk intelligence and Earth observation.
    </p>
</div>
""", unsafe_allow_html=True)

# SIDEBAR
st.sidebar.markdown("""
<div style="padding:12px 0 20px 0;">
<h1 style="color:#48d6e8!important;letter-spacing:3px;">AETHER</h1>
<p style="font-size:12px;color:#789db6!important;">
INTELLIGENCE CONSOLE
</p>
</div>
""", unsafe_allow_html=True)

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Dashboard",
        "System Health",
        "AI Engine",
        "Risk Assessment",
        "Satellite Analysis",
        "Change Detection",
        "Project Information"
    ]
)

st.sidebar.divider()
st.sidebar.markdown("**SYSTEM STATUS**")
st.sidebar.success("PLATFORM ONLINE")
st.sidebar.caption("AETHER Research Platform")
st.sidebar.caption("Version 1.0 | 2026")


# DASHBOARD
if page == "Dashboard":

    import os

    st.markdown("""
    <style>
    .aether-main-hero {
        position: relative;
        padding: 35px 30px;
        border-radius: 26px;
        border: 1px solid rgba(95,220,255,.25);
        background:
            radial-gradient(circle at 80% 20%, rgba(130,90,255,.25), transparent 35%),
            radial-gradient(circle at 10% 80%, rgba(0,200,190,.18), transparent 35%),
            linear-gradient(135deg,#101b30,#0a1221 65%,#17233a);
        box-shadow: 0 15px 45px rgba(0,0,0,.25);
        margin-bottom: 25px;
    }

    .aether-eyebrow {
        color: #56d9ed;
        font-size: 11px;
        letter-spacing: 3px;
        font-weight: 800;
    }

    .aether-title {
        font-size: 46px;
        font-weight: 900;
        letter-spacing: 3px;
        margin-top: 10px;
        background: linear-gradient(90deg,#4be0ed,#ffffff,#b5a2ff);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }

    .aether-subtitle {
        color: #b8c9dc;
        font-size: 16px;
        line-height: 1.8;
    }

    .aether-mini {
        color: #76a8c9;
        font-size: 11px;
        letter-spacing: 1.5px;
    }

    .aether-module {
        background: linear-gradient(145deg,rgba(21,37,59,.95),rgba(11,19,32,.92));
        border: 1px solid rgba(120,160,220,.16);
        border-radius: 20px;
        padding: 18px;
        transition: .25s ease;
        margin-bottom: 12px;
    }

    .aether-module:hover {
        border-color: rgba(70,215,235,.45);
        transform: translateY(-3px);
    }

    .aether-module-title {
        font-weight: 800;
        font-size: 17px;
        color: #eaf6ff;
    }

    .aether-module-text {
        color: #9fb6cb;
        font-size: 13px;
        line-height: 1.7;
    }

    .aether-section-label {
        font-size: 11px;
        color: #58d8e9;
        letter-spacing: 2px;
        font-weight: 800;
    }

    .aether-founder-card {
        background: linear-gradient(145deg,#18263a,#101827);
        border: 1px solid rgba(240,190,100,.3);
        border-radius: 22px;
        padding: 20px;
    }

    </style>
    """, unsafe_allow_html=True)

    # HERO
    st.markdown("""
    <div class="aether-main-hero">
        <div class="aether-eyebrow">EARTH OBSERVATION • ARTIFICIAL INTELLIGENCE</div>
        <div class="aether-title">AETHER</div>
        <div class="aether-subtitle">
            Earth Intelligence. Beyond Observation.<br>
            An integrated workspace for satellite analysis,
            environmental monitoring and geospatial intelligence.
        </div>
    </div>
    """, unsafe_allow_html=True)

    # STATUS
    st.markdown('<div class="aether-section-label">PLATFORM OVERVIEW</div>',
                unsafe_allow_html=True)

    c1,c2,c3,c4 = st.columns(4)

    c1.metric("Platform","ONLINE")
    c2.metric("Intelligence Modules","06")
    c3.metric("Processing","READY")
    c4.metric("Release","1.0")

    st.divider()

    # FOUNDER + INTRO
    left,right = st.columns([1,2],gap="large")

    with left:

        founder_path = os.path.join("assets","founder.jpg")

        if os.path.exists(founder_path):
            st.image(founder_path,use_container_width=True)

        st.markdown("""
        <div class="aether-founder-card">
            <div class="aether-section-label">PROJECT FOUNDER</div>
            <h3 style="color:#f2d28a;margin-top:10px;">
                Founder & Developer
            </h3>
            <p style="color:#b8c9dc;font-size:14px;">
                Building AETHER — an AI-powered platform
                for Earth observation and geospatial intelligence.
            </p>
        </div>
        """,unsafe_allow_html=True)

    with right:

        st.markdown("""
        <div class="aether-main-hero" style="min-height:300px;">
            <div class="aether-eyebrow">MISSION</div>
            <h2 style="color:white;">
                Understanding our planet through data.
            </h2>
            <p class="aether-subtitle">
                AETHER brings satellite imagery, geospatial tools,
                environmental indicators and analytical workflows
                together in one research-oriented platform.
            </p>
            <br>
            <div class="aether-mini">
                SATELLITE DATA / AI / GIS / ENVIRONMENT
            </div>
        </div>
        """,unsafe_allow_html=True)

    st.divider()

    # MODULES
    st.markdown('<div class="aether-section-label">INTELLIGENCE WORKSPACE</div>',
                unsafe_allow_html=True)

    st.subheader("Explore the Platform")

    modules = [
        ("🛰️","Satellite Analysis",
         "Explore GeoTIFF imagery, spectral bands and raster statistics.",
         "assets/change_detection.jpg"),
        ("🌍","Geospatial Intelligence",
         "Geographic analysis and spatial visualization.",
         "assets/vegetation.jpg"),
        ("🌿","Environmental Analysis",
         "Explore environmental indicators and monitoring workflows.",
         "assets/water.jpg"),
        ("🔄","Change Detection",
         "Compare satellite imagery across different observations.",
         "assets/change_detection.jpg"),
        ("🧠","AI Intelligence",
         "Explore AI interfaces and analytical workflows.",
         "assets/vegetation.jpg"),
        ("⚠️","Risk Intelligence",
         "Environmental risk evaluation and alert interfaces.",
         "assets/water.jpg")
    ]

    for i in range(0,6,3):

        cols = st.columns(3,gap="medium")

        for j,col in enumerate(cols):

            icon,title,desc,img = modules[i+j]

            with col:

                if os.path.exists(img):
                    st.image(img,use_container_width=True)

                st.markdown(f"""
                <div class="aether-module">
                    <div style="font-size:28px;">{icon}</div>
                    <div class="aether-module-title">{title}</div>
                    <div class="aether-module-text">{desc}</div>
                </div>
                """,unsafe_allow_html=True)

    st.divider()

    # MAP
    st.markdown('<div class="aether-section-label">GEOSPATIAL VIEW</div>',
                unsafe_allow_html=True)

    st.subheader("Geospatial Visualization")

    try:

        import pydeck as pdk
        import pandas as pd

        map_data = pd.DataFrame({
            "name":["AETHER Demonstration Point"],
            "lat":[30.0444],
            "lon":[31.2357]
        })

        st.pydeck_chart(
            pdk.Deck(
                initial_view_state=pdk.ViewState(
                    latitude=30.0444,
                    longitude=31.2357,
                    zoom=5,
                    pitch=30
                ),
                layers=[
                    pdk.Layer(
                        "ScatterplotLayer",
                        data=map_data,
                        get_position="[lon,lat]",
                        get_color="[45,210,235,200]",
                        get_radius=15000,
                        pickable=True
                    )
                ],
                tooltip={"text":"{name}"}
            ),
            use_container_width=True
        )

        st.caption("Demonstration map — no live satellite feed.")

    except Exception as e:
        st.warning(f"Map unavailable: {e}")

    st.divider()

    st.markdown("""
    <div style="text-align:center;padding:20px;">
        <div class="aether-section-label">AETHER INTELLIGENCE</div>
        <p style="color:#8da9c0;">
            Observe • Analyze • Understand
        </p>
    </div>
    """,unsafe_allow_html=True)


# SYSTEM HEALTH# SYSTEM HEALTH
elif page == "System Health":

    st.header("System Health Monitor")
    st.caption("Core module import verification")

    engines = [
        "ai_engine",
        "alert_engine",
        "prediction_engine",
        "geospatial_engine",
        "change_detection"
    ]

    results = []

    for engine in engines:
        try:
            importlib.import_module(engine)
            status = "PASS"
        except Exception:
            status = "NOT AVAILABLE"

        results.append({"Engine":engine,"Status":status})

    passed = sum(1 for r in results if r["Status"]=="PASS")

    c1,c2,c3 = st.columns(3)

    c1.metric("Available Modules",passed)
    c2.metric("Total Modules",len(engines))
    c3.metric("Audit Status",f"{passed}/{len(engines)}")

    st.divider()

    for item in results:
        if item["Status"]=="PASS":
            st.success(f'{item["Engine"]}  |  {item["Status"]}')
        else:
            st.warning(f'{item["Engine"]}  |  {item["Status"]}')

    st.caption("Import checks do not verify complete engine functionality.")

    if st.button("Refresh System Audit"):
        st.rerun()

# AI ENGINE
elif page == "AI Engine":

    st.header("AI Analysis Console")
    st.caption("Interactive demonstration interface")

    with st.container(border=True):

        value = st.slider(
            "Analysis Input",
            min_value=0,
            max_value=100,
            value=50
        )

        if st.button("Execute Analysis",key="ai_run"):

            st.success("Analysis interface executed.")

            c1,c2 = st.columns(2)

            c1.metric("Input Value",f"{value}/100")
            c2.metric("Input Category",
                      "HIGH" if value>=75 else
                      "MODERATE" if value>=40 else "LOW")

            if value>=75:
                st.warning("High input level")
            elif value>=40:
                st.info("Moderate input level")
            else:
                st.success("Low input level")

            st.caption(
                "Demonstration output. This is not a validated "
                "AI prediction."
            )

# RISK ASSESSMENT
elif page == "Risk Assessment":

    st.header("Environmental Risk Intelligence")
    st.caption("Risk evaluation interface")

    with st.container(border=True):

        risk_score = st.number_input(
            "Risk Score",
            min_value=0.0,
            max_value=100.0,
            value=25.0,
            step=1.0
        )

        if st.button("Evaluate Risk",key="risk_run"):

            try:
                from alert_engine import AETHERAlertEngine

                engine = AETHERAlertEngine()
                result = engine.evaluate_risk(risk_score)

                st.subheader("Assessment Result")
                st.json(result)

            except Exception:

                if risk_score>=75:
                    st.error("CRITICAL RISK")
                elif risk_score>=50:
                    st.warning("HIGH RISK")
                elif risk_score>=25:
                    st.info("MODERATE RISK")
                else:
                    st.success("LOW RISK")

                st.caption(
                    "Fallback demonstration: alert engine "
                    "could not be executed."
                )

# PROJECT INFORMATION


elif page == "Satellite Analysis":

    st.header("Satellite Intelligence")
    st.caption("EARTH OBSERVATION / GEOTIFF ANALYSIS")

    st.markdown("""
    <div class="dash-banner">
        <div class="dash-label">SATELLITE DATA LABORATORY</div>
        <h3 style="margin:0;color:#67e8f9;">Explore Your Earth Observation Data</h3>
        <p style="margin-top:8px;">
        Upload, inspect and visualize multispectral satellite imagery
        through the AETHER analysis workspace.
        </p>
    </div>
    """, unsafe_allow_html=True)

    uploaded = st.file_uploader(
        "Upload Satellite Image (GeoTIFF)",
        type=["tif", "tiff"],
        help="Select a local GeoTIFF satellite image."
    )

    if uploaded is not None:

        try:
            import rasterio
            import numpy as np

            with rasterio.MemoryFile(uploaded.getvalue()) as memfile:
                with memfile.open() as src:

                    st.success("Satellite image loaded successfully.")

                    st.subheader("Scene Information")

                    c1, c2, c3, c4 = st.columns(4)

                    c1.metric("Image Width", f"{src.width:,} px")
                    c2.metric("Image Height", f"{src.height:,} px")
                    c3.metric("Spectral Bands", src.count)
                    c4.metric("File Size", f"{uploaded.size / 1024:.1f} KB")

                    st.divider()

                    info1, info2 = st.columns(2)

                    with info1:
                        st.markdown("""
                        <div class="dash-card dash-cyan">
                        <h3>🌍 Geographic Reference</h3>
                        </div>
                        """, unsafe_allow_html=True)

                        st.write("**Coordinate System:**", str(src.crs or "Not defined"))
                        st.write("**Geographic Bounds:**", str(src.bounds))
                        st.write("**Pixel Resolution:**", str(src.res))

                    with info2:
                        st.markdown("""
                        <div class="dash-card dash-violet">
                        <h3>🛰️ Raster Properties</h3>
                        </div>
                        """, unsafe_allow_html=True)

                        st.write("**Data Types:**", str(src.dtypes))
                        st.write("**NoData Value:**", str(src.nodata))
                        st.write("**Image Driver:**", str(src.driver))

                    st.divider()

                    st.subheader("Image Visualization")

                    display_mode = st.selectbox(
                        "Visualization Mode",
                        ["RGB Composite", "Single Band"],
                        disabled=src.count < 3
                    )

                    if display_mode == "RGB Composite" and src.count >= 3:

                        band_options = list(range(1, src.count + 1))

                        selected_bands = st.selectbox(
                            "RGB Band Combination",
                            [
                                (1, 2, 3)
                            ] + [
                                (i, j, k)
                                for i in band_options
                                for j in band_options
                                for k in band_options
                                if len({i, j, k}) == 3
                                and (i, j, k) != (1, 2, 3)
                            ],
                            format_func=lambda x: f"R: Band {x[0]} | G: Band {x[1]} | B: Band {x[2]}"
                        )

                        image = src.read(list(selected_bands)).astype(np.float32)
                        image = np.transpose(image, (1, 2, 0))

                        preview = np.zeros_like(image, dtype=np.float32)

                        for i in range(3):
                            band = image[:, :, i]
                            valid = np.isfinite(band)

                            if src.nodata is not None:
                                valid &= band != src.nodata

                            if valid.any():
                                low, high = np.percentile(
                                    band[valid], [2, 98]
                                )

                                if high > low:
                                    preview[:, :, i] = np.where(
                                        valid,
                                        np.clip((band - low) / (high - low), 0, 1),
                                        0
                                    )

                        st.image(
                            preview,
                            caption="Satellite RGB Composite",
                            use_container_width=True
                        )

                    else:

                        selected_band = st.selectbox(
                            "Select Spectral Band",
                            list(range(1, src.count + 1))
                        )

                        band = src.read(selected_band).astype(np.float32)
                        valid = np.isfinite(band)

                        if src.nodata is not None:
                            valid &= band != src.nodata

                        preview = np.zeros_like(band, dtype=np.float32)

                        if valid.any():
                            low, high = np.percentile(
                                band[valid], [2, 98]
                            )

                            if high > low:
                                preview = np.where(
                                    valid,
                                    np.clip((band - low) / (high - low), 0, 1),
                                    0
                                )

                        st.image(
                            preview,
                            caption=f"Satellite Band {selected_band}",
                            use_container_width=True,
                            clamp=True
                        )

                    st.divider()

                    st.subheader("Spectral Data Statistics")

                    if display_mode == "RGB Composite" and src.count >= 3:
                        stats_bands = list(selected_bands)
                    else:
                        stats_bands = [selected_band]

                    for band_number in stats_bands:

                        data = src.read(band_number).astype(np.float32)
                        valid_data = data[np.isfinite(data)]

                        if src.nodata is not None:
                            valid_data = valid_data[
                                valid_data != src.nodata
                            ]

                        if valid_data.size == 0:
                            st.warning(f"Band {band_number}: No valid pixels.")
                            continue

                        a, b, c, d = st.columns(4)

                        a.metric("Band", band_number)
                        b.metric("Minimum", f"{np.min(valid_data):.3f}")
                        c.metric("Maximum", f"{np.max(valid_data):.3f}")
                        d.metric("Mean", f"{np.mean(valid_data):.3f}")

                    st.caption(
                        "Image visualization uses percentile contrast stretching. "
                        "Displayed statistics exclude NoData and invalid values."
                    )

        except Exception as e:
            st.error(f"Satellite processing error: {e}")
            st.exception(e)

    else:

        st.markdown("""
        <div class="dash-card dash-blue">
            <div class="dash-icon">🛰️</div>
            <h3>Waiting for Satellite Imagery</h3>
            <p>
            Upload a GeoTIFF image to explore its geographic properties,
            spectral bands, visual composition and raster statistics.
            </p>
        </div>
        """, unsafe_allow_html=True)

        st.info("Supported formats: .TIF and .TIFF")



elif page == "Change Detection":

    st.header("Satellite Change Detection")
    st.caption("Comparative image analysis interface")

    import numpy as np
    import rasterio
    from rasterio.io import MemoryFile

    col1, col2 = st.columns(2)

    with col1:
        old_file = st.file_uploader(
            "Upload Older Image",
            type=["tif", "tiff"],
            key="old_image"
        )

    with col2:
        new_file = st.file_uploader(
            "Upload Newer Image",
            type=["tif", "tiff"],
            key="new_image"
        )

    if old_file is not None and new_file is not None:

        try:
            with MemoryFile(old_file.getvalue()) as mem1:
                with mem1.open() as src1:
                    old_data = src1.read(1).astype(np.float32)
                    old_profile = src1.profile.copy()
                    old_crs = src1.crs
                    old_nodata = src1.nodata

            with MemoryFile(new_file.getvalue()) as mem2:
                with mem2.open() as src2:
                    new_data = src2.read(1).astype(np.float32)
                    new_profile = src2.profile.copy()
                    new_crs = src2.crs
                    new_nodata = src2.nodata

            st.subheader("Image Compatibility")

            compatible = (
                old_data.shape == new_data.shape
                and old_crs == new_crs
                and old_profile.get("transform") == new_profile.get("transform")
            )

            if not compatible:
                st.warning(
                    "Images differ in dimensions, CRS or spatial alignment. "
                    "Direct pixel comparison may not be valid."
                )

            st.write("Older image:", old_data.shape, old_crs)
            st.write("Newer image:", new_data.shape, new_crs)

            if old_data.shape != new_data.shape:
                st.error(
                    "Image dimensions differ. Please use aligned images "
                    "with the same dimensions."
                )

            elif old_crs != new_crs or old_profile.get("transform") != new_profile.get("transform"):
                st.error(
                    "Images are not spatially aligned. "
                    "Direct comparison is disabled."
                )

            else:

                old_valid = np.isfinite(old_data)
                new_valid = np.isfinite(new_data)

                if old_nodata is not None:
                    old_valid &= old_data != old_nodata

                if new_nodata is not None:
                    new_valid &= new_data != new_nodata

                valid = old_valid & new_valid

                if not valid.any():
                    st.error("No valid overlapping pixels were found.")

                else:

                    difference = np.abs(old_data - new_data)

                    difference[~valid] = 0

                    threshold = st.slider(
                        "Experimental Difference Threshold",
                        min_value=0.0,
                        max_value=1.0,
                        value=0.15,
                        step=0.01
                    )

                    scale = np.percentile(
                        difference[valid], 98
                    )

                    if scale > 0:
                        normalized = np.clip(
                            difference / scale, 0, 1
                        )
                    else:
                        normalized = np.zeros_like(difference)

                    change_mask = (
                        normalized >= threshold
                    ) & valid

                    change_percent = (
                        change_mask.sum() / valid.sum()
                    ) * 100

                    c1, c2, c3 = st.columns(3)

                    c1.metric("Valid Pixels", int(valid.sum()))
                    c2.metric(
                        "Difference Pixels",
                        int(change_mask.sum())
                    )
                    c3.metric(
                        "Relative Difference",
                        f"{change_percent:.2f}%"
                    )

                    st.divider()

                    c1, c2 = st.columns(2)

                    with c1:
                        st.subheader("Older Image")
                        st.image(
                            old_data,
                            caption="Band 1",
                            use_container_width=True
                        )

                    with c2:
                        st.subheader("Newer Image")
                        st.image(
                            new_data,
                            caption="Band 1",
                            use_container_width=True
                        )

                    st.subheader("Difference Visualization")

                    st.image(
                        normalized,
                        caption="Normalized absolute pixel difference",
                        use_container_width=True
                    )

                    st.subheader("Experimental Change Mask")

                    st.image(
                        change_mask.astype(np.float32),
                        caption="Thresholded pixel differences",
                        use_container_width=True
                    )

                    st.info(
                        "This is a preliminary single-band pixel comparison. "
                        "Differences may reflect lighting, season, sensor, "
                        "noise or alignment rather than actual environmental change."
                    )

                    if st.button("Generate Intelligence PDF Report"):
                        from io import BytesIO
                        from reportlab.lib.pagesizes import A4
                        from reportlab.platypus import (
                            SimpleDocTemplate, Paragraph, Spacer, Table,
                            TableStyle
                        )
                        from reportlab.lib import colors
                        from reportlab.lib.styles import getSampleStyleSheet

                        buffer = BytesIO()
                        doc = SimpleDocTemplate(
                            buffer,
                            pagesize=A4,
                            rightMargin=40,
                            leftMargin=40,
                            topMargin=40,
                            bottomMargin=40
                        )

                        styles = getSampleStyleSheet()
                        story = []

                        story.append(Paragraph(
                            "AETHER | Intelligence Report",
                            styles["Title"]
                        ))
                        story.append(Spacer(1, 16))

                        story.append(Paragraph(
                            "Experimental Satellite Change Detection",
                            styles["Heading2"]
                        ))
                        story.append(Spacer(1, 12))

                        report_data = [
                            ["Parameter", "Result"],
                            ["Older image", old_file.name],
                            ["Newer image", new_file.name],
                            ["Image dimensions", str(old_data.shape)],
                            ["Coordinate Reference System", str(old_crs)],
                            ["Valid pixels", str(int(valid.sum()))],
                            ["Difference pixels", str(int(change_mask.sum()))],
                            ["Experimental threshold", str(threshold)],
                            ["Relative difference", f"{change_percent:.2f}%"],
                            ["Compatibility", "Spatial alignment verified"]
                        ]

                        table = Table(
                            report_data,
                            colWidths=[190, 290]
                        )

                        table.setStyle(TableStyle([
                            ("BACKGROUND", (0,0), (-1,0),
                             colors.HexColor("#10253B")),
                            ("TEXTCOLOR", (0,0), (-1,0),
                             colors.white),
                            ("GRID", (0,0), (-1,-1), 0.5,
                             colors.grey),
                            ("BACKGROUND", (0,1), (-1,-1),
                             colors.whitesmoke),
                            ("PADDING", (0,0), (-1,-1), 8),
                            ("VALIGN", (0,0), (-1,-1), "MIDDLE")
                        ]))

                        story.append(table)
                        story.append(Spacer(1, 20))

                        story.append(Paragraph(
                            "Interpretation Limitations",
                            styles["Heading2"]
                        ))

                        story.append(Paragraph(
                            "This report presents an experimental single-band "
                            "pixel comparison. Pixel differences may arise from "
                            "seasonal conditions, illumination, sensor noise, "
                            "surface conditions, or residual image alignment "
                            "differences. The result is not a validated "
                            "environmental change classification.",
                            styles["BodyText"]
                        ))

                        story.append(Spacer(1, 16))

                        story.append(Paragraph(
                            "AETHER | AI & Geospatial Intelligence",
                            styles["Normal"]
                        ))

                        doc.build(story)
                        buffer.seek(0)

                        st.download_button(
                            "Download AETHER PDF Report",
                            data=buffer.getvalue(),
                            file_name="AETHER_Change_Detection_Report.pdf",
                            mime="application/pdf"
                        )

        except Exception as e:
            st.error(f"Comparison error: {e}")

    else:
        st.info(
            "Upload two GeoTIFF images to begin comparative analysis."
        )

elif page == "Project Information":

    st.header("About AETHER")

    st.markdown("""
    <div class="hero">
        <div class="hero-title">AETHER</div>
        <div class="hero-sub">
        AI-Powered Geospatial Intelligence Platform
        </div>
    </div>
    """,unsafe_allow_html=True)

    st.markdown("""
    ### Research Focus

    - Artificial Intelligence & Machine Learning
    - Satellite & Earth Observation
    - Geospatial Analysis
    - Environmental Monitoring
    - Risk Assessment
    - Intelligent Alert Systems

    ### Vision

    Develop an integrated intelligence platform supporting
    environmental understanding, spatial analysis and
    data-driven research.

    ### Technology

    Python â€¢ Streamlit â€¢ AI â€¢ Geospatial Processing
    """)

    st.divider()

    st.write("Developer: AETHER Project Team")
    st.write("Platform: Python & Streamlit")
    st.write("Status: Under Development")

# FOOTER
st.divider()

st.markdown("""
<div style="text-align:center;padding:15px;color:#7296ad;">
AETHER | AI & GEOSPATIAL INTELLIGENCE<br>
Research Platform â€¢ 2026
</div>
""",unsafe_allow_html=True)

