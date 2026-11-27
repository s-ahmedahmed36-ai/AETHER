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
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

.stApp {
    background:
        radial-gradient(circle at 10% 10%, rgba(0,160,210,.12), transparent 30%),
        radial-gradient(circle at 90% 80%, rgba(30,90,160,.15), transparent 30%),
        #07111f;
    color: #eaf4ff;
    font-family: Inter, sans-serif;
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg,#081525,#0c1b2e);
    border-right: 1px solid rgba(72,214,232,.15);
}

[data-testid="stSidebar"] * {
    color: #d8e9f6 !important;
}

h1,h2,h3 {
    color: #e8f7ff !important;
    font-weight: 700 !important;
}

p, label, span {
    color: #c2d5e6;
}

div[data-testid="stMetric"] {
    background: linear-gradient(145deg,#10253b,#0c1c30);
    border: 1px solid rgba(72,214,232,.20);
    border-radius: 16px;
    padding: 20px;
    box-shadow: 0 8px 30px rgba(0,0,0,.15);
}

div[data-testid="stMetricLabel"] {
    color: #8db6cc !important;
}

div[data-testid="stMetricValue"] {
    color: #48d6e8 !important;
}

.stButton > button {
    background: linear-gradient(90deg,#087e9b,#10a8c5);
    color: white;
    border: 0;
    border-radius: 10px;
    padding: 0.6rem 1.2rem;
    font-weight: 700;
    transition: .25s;
}

.stButton > button:hover {
    transform: translateY(-2px);
    box-shadow: 0 5px 20px rgba(16,168,197,.3);
    color: white;
}

div[data-testid="stVerticalBlockBorderWrapper"] {
    border-color: rgba(72,214,232,.16);
    border-radius: 16px;
}

.stSlider, .stNumberInput {
    padding-top: 10px;
}

hr {
    border-color: rgba(72,214,232,.16);
}

.hero {
    padding: 30px;
    background: linear-gradient(120deg,rgba(12,36,59,.95),rgba(8,20,35,.8));
    border: 1px solid rgba(72,214,232,.20);
    border-radius: 20px;
    margin-bottom: 20px;
}

.hero-title {
    font-size: 42px;
    font-weight: 800;
    letter-spacing: 3px;
    color: #48d6e8;
}

.hero-sub {
    font-size: 16px;
    color: #a8c8de;
}

.tag {
    display: inline-block;
    background: rgba(16,168,197,.13);
    border: 1px solid rgba(72,214,232,.2);
    border-radius: 30px;
    padding: 5px 12px;
    color: #48d6e8;
    font-size: 12px;
}

.section-card {
    background: linear-gradient(145deg,#10253b,#0b1a2d);
    border: 1px solid rgba(72,214,232,.15);
    border-radius: 16px;
    padding: 22px;
    min-height: 150px;
}

.section-card h3 {
    color: #48d6e8 !important;
}

footer {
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

    st.header("Intelligence Dashboard")
    st.caption("Platform overview and operational summary")

    c1,c2,c3,c4 = st.columns(4)

    c1.metric("Platform Status","ONLINE")
    c2.metric("Core Modules","5")
    c3.metric("AI Interface","ACTIVE")
    c4.metric("Platform","AETHER")

    st.divider()

    st.subheader("Core Intelligence Modules")

    c1,c2,c3 = st.columns(3)

    with c1:
        st.markdown("""
        <div class="section-card">
        <h3>Geospatial Intelligence</h3>
        <p>Spatial processing and geographic data analysis.</p>
        </div>
        """,unsafe_allow_html=True)

    with c2:
        st.markdown("""
        <div class="section-card">
        <h3>AI Analysis</h3>
        <p>Artificial intelligence and analytical interfaces.</p>
        </div>
        """,unsafe_allow_html=True)

    with c3:
        st.markdown("""
        <div class="section-card">
        <h3>Earth Observation</h3>
        <p>Satellite imagery and environmental observation.</p>
        </div>
        """,unsafe_allow_html=True)

    c1,c2,c3 = st.columns(3)

    with c1:
        st.markdown("""
        <div class="section-card">
        <h3>Environmental Analysis</h3>
        <p>Environmental monitoring and data interpretation.</p>
        </div>
        """,unsafe_allow_html=True)

    with c2:
        st.markdown("""
        <div class="section-card">
        <h3>Risk Intelligence</h3>
        <p>Risk evaluation and assessment interfaces.</p>
        </div>
        """,unsafe_allow_html=True)

    with c3:
        st.markdown("""
        <div class="section-card">
        <h3>Smart Alerts</h3>
        <p>Alert evaluation and intelligent notifications.</p>
        </div>
        """,unsafe_allow_html=True)

    st.divider()


    st.divider()

    st.subheader("Geospatial Intelligence Map")
    st.caption("Interactive geographic visualization")

    try:
        import pydeck as pdk
        import pandas as pd

        map_data = pd.DataFrame({
            "name": ["AETHER Central Observation"],
            "lat": [30.0444],
            "lon": [31.2357],
            "intensity": [75]
        })

        st.pydeck_chart(
            pdk.Deck(
                map_style=None,
                initial_view_state=pdk.ViewState(
                    latitude=30.0444,
                    longitude=31.2357,
                    zoom=5,
                    pitch=35
                ),
                layers=[
                    pdk.Layer(
                        "ScatterplotLayer",
                        data=map_data,
                        get_position="[lon, lat]",
                        get_color="[0, 210, 230, 200]",
                        get_radius=15000,
                        pickable=True
                    )
                ],
                tooltip={"text": "{name}"}
            ),
            use_container_width=True
        )

        st.caption("Visualization demonstration — not live satellite data.")

    except Exception as e:
        st.error(f"Map initialization failed: {e}")

    st.subheader("Platform Overview")

    st.write(
        "AETHER is a research-oriented intelligence platform "
        "designed to integrate artificial intelligence, geospatial "
        "processing, environmental monitoring and risk assessment."
    )

# SYSTEM HEALTH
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

    st.header("Satellite Image Analysis")
    st.caption("GeoTIFF image inspection and preview")

    uploaded = st.file_uploader(
        "Upload Satellite Image",
        type=["tif", "tiff"]
    )

    if uploaded is not None:

        try:
            import rasterio
            import numpy as np

            with rasterio.MemoryFile(uploaded.getvalue()) as memfile:
                with memfile.open() as src:

                    st.subheader("Image Information")

                    c1, c2, c3 = st.columns(3)
                    c1.metric("Width", src.width)
                    c2.metric("Height", src.height)
                    c3.metric("Bands", src.count)

                    st.write("**CRS:**", str(src.crs))
                    st.write("**Bounds:**", str(src.bounds))
                    st.write("**Data Type:**", str(src.dtypes))
                    st.write("**NoData:**", str(src.nodata))

                    st.divider()
                    st.subheader("Image Preview")

                    if src.count >= 3:
                        image = src.read([1, 2, 3]).astype(np.float32)
                        image = np.transpose(image, (1, 2, 0))

                        preview = np.zeros_like(image)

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
                                    preview[:, :, i] = np.clip(
                                        (band - low) / (high - low),
                                        0, 1
                                    )

                        st.image(
                            preview,
                            caption="RGB Preview",
                            use_container_width=True
                        )

                    else:
                        band = src.read(1).astype(np.float32)
                        valid = np.isfinite(band)

                        if src.nodata is not None:
                            valid &= band != src.nodata

                        preview = np.zeros_like(band)

                        if valid.any():
                            low, high = np.percentile(
                                band[valid], [2, 98]
                            )

                            if high > low:
                                preview = np.clip(
                                    (band - low) / (high - low),
                                    0, 1
                                )

                        st.image(
                            preview,
                            caption="Single-band Preview",
                            use_container_width=True
                        )

                    st.success("Image inspection completed.")

        except Exception as e:
            st.error(f"Image processing error: {e}")

    else:
        st.info("Upload a GeoTIFF file to begin inspection.")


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
