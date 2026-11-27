

import streamlit as st
import pandas as pd
import tempfile
import os
import matplotlib.pyplot as plt

from unified_engine import AETHERUnifiedEngine
from report_generator import AETHERReportGenerator


# ==========================================
# AETHER COMMAND CENTER
# ==========================================

st.set_page_config(
    page_title="AETHER | Command Center",
    page_icon="🌍",
    layout="wide"
)

st.markdown("""

<style>
.stApp {
    background: linear-gradient(145deg, #07111f, #0b1d30);
    color: #e8f1f8;
}
h1, h2, h3 {
    color: #e8f1f8 !important;
}
[data-testid="stMetric"] {
    background: linear-gradient(135deg, #102a40, #15374d);
    border: 1px solid #00bfa6;
    padding: 20px;
    border-radius: 16px;
}
[data-testid="stMetricValue"] {
    color: #55d6c2 !important;
}
section[data-testid="stSidebar"] {
    background: #091827;
    border-right: 1px solid #1b4057;
}
.stButton button[kind="primary"] {
    background: linear-gradient(90deg, #00bfa6, #35b6e8);
    color: #07111f;
    border: none;
    border-radius: 10px;
    font-weight: bold;
}
div[data-testid="stFileUploader"] {
    background: #10253a;
    border: 1px dashed #00bfa6;
    border-radius: 14px;
}
hr {
    border-color: #24445b !important;
}
</style>

""", unsafe_allow_html=True)


# ==========================================
# HEADER
# ==========================================

st.title("🌍 AETHER")
st.subheader("Environmental Intelligence Command Center")

st.caption(
    "Satellite Intelligence | AI Analytics | "
    "Environmental Monitoring | Risk Intelligence"
)

st.divider()


# ==========================================
# SESSION STATE
# ==========================================

if "aether_results" not in st.session_state:
    st.session_state.aether_results = None

if "aether_report" not in st.session_state:
    st.session_state.aether_report = None


# ==========================================
# SIDEBAR
# ==========================================

st.sidebar.title("AETHER CONTROL CENTER")

st.sidebar.success("Platform Interface: Online")

st.sidebar.markdown("### Analysis Configuration")

red_band = st.sidebar.number_input(
    "Red Band",
    min_value=1,
    value=3,
    step=1
)

green_band = st.sidebar.number_input(
    "Green Band",
    min_value=1,
    value=2,
    step=1
)

nir_band = st.sidebar.number_input(
    "NIR Band",
    min_value=1,
    value=4,
    step=1
)

st.sidebar.info(
    "Upload a satellite GeoTIFF image to start "
    "the environmental intelligence workflow."
)


# ==========================================
# FILE UPLOAD
# ==========================================

st.header("Satellite Data Acquisition")

col1, col2 = st.columns(2)

with col1:
    after_file = st.file_uploader(
        "Upload Current Satellite Image",
        type=["tif", "tiff"],
        key="after_image"
    )

with col2:
    before_file = st.file_uploader(
        "Upload Previous Satellite Image (Optional)",
        type=["tif", "tiff"],
        key="before_image"
    )

st.caption(
    "Upload two images to enable Change Detection "
    "and Environmental Risk Assessment."
)


# ==========================================
# ANALYSIS FUNCTION
# ==========================================

def save_uploaded_file(uploaded_file):

    temp = tempfile.NamedTemporaryFile(
        delete=False,
        suffix=".tif"
    )

    temp.write(uploaded_file.getvalue())
    temp.close()

    return temp.name


def run_analysis():

    temp_paths = []

    try:

        current_path = save_uploaded_file(after_file)
        temp_paths.append(current_path)

        previous_path = None

        if before_file is not None:
            previous_path = save_uploaded_file(before_file)
            temp_paths.append(previous_path)

        engine = AETHERUnifiedEngine()

        with st.spinner(
            "AETHER is processing satellite data..."
        ):

            results = engine.analyze(
                image_path=current_path,
                before_path=previous_path,
                after_path=current_path if previous_path else None,
                red_band=int(red_band),
                green_band=int(green_band),
                nir_band=int(nir_band)
            )

            summary = engine.get_summary()

        st.session_state.aether_results = results
        st.session_state.aether_summary = summary

    finally:

        for path in temp_paths:
            if os.path.exists(path):
                os.remove(path)


# ==========================================
# RUN ANALYSIS
# ==========================================

if after_file is not None:

    if st.button(
        "🚀 RUN AETHER INTELLIGENCE",
        type="primary",
        use_container_width=True
    ):

        try:
            run_analysis()
            st.success("AETHER analysis completed successfully!")

        except Exception as error:
            st.error(f"Analysis Error: {error}")

else:

    st.info(
        "Upload a current satellite image to begin analysis."
    )


# ==========================================
# RESULTS
# ==========================================

results = st.session_state.aether_results

if results:

    st.divider()

    st.header("Environmental Intelligence Overview")

    image_info = results["image_information"]

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Image Bands", image_info["bands"])
    c2.metric("Image Width", image_info["width"])
    c3.metric("Image Height", image_info["height"])
    c4.metric("Coordinate System", image_info["crs"])

    # --------------------------------------
    # SATELLITE INTELLIGENCE
    # --------------------------------------

    st.divider()
    st.header("🛰️ Satellite Intelligence")

    satellite = results["satellite_intelligence"]
    satellite_stats = satellite["statistics"]

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Mean NDVI",
        f"{satellite_stats['Mean NDVI']:.3f}"
    )

    c2.metric(
        "Maximum NDVI",
        f"{satellite_stats['Maximum NDVI']:.3f}"
    )

    c3.metric(
        "Vegetation Coverage",
        f"{satellite_stats['Vegetation Pixels (%)']:.2f}%"
    )

    st.pyplot(satellite["figure"])

    # --------------------------------------
    # VEGETATION INTELLIGENCE
    # --------------------------------------

    st.divider()
    st.header("🌱 Vegetation Intelligence")

    vegetation = results["vegetation_intelligence"]

    st.json(vegetation["statistics"])

    st.pyplot(vegetation["figure"])

    # --------------------------------------
    # WATER INTELLIGENCE
    # --------------------------------------

    st.divider()
    st.header("💧 Water Intelligence")

    water = results["water_intelligence"]

    st.json(water["statistics"])

    st.pyplot(water["figure"])

    # --------------------------------------
    # CHANGE DETECTION
    # --------------------------------------

    st.divider()
    st.header("📡 Environmental Change Detection")

    change = results["change_detection"]

    if change:

        st.success("Temporal change analysis completed.")

        st.json(change["statistics"])

    else:

        st.warning(
            "Upload a previous satellite image to activate "
            "Change Detection."
        )

    # --------------------------------------
    # RISK ASSESSMENT
    # --------------------------------------

    st.divider()
    st.header("⚠️ Environmental Risk Intelligence")

    risk = results["risk_assessment"]

    if risk:

        score = risk["Environmental Risk Score"]
        level = risk["Risk Level"]

        c1, c2 = st.columns(2)

        c1.metric(
            "Environmental Risk Score",
            f"{score}/100"
        )

        c2.metric(
            "Risk Classification",
            level
        )

        st.progress(score / 100)

        st.subheader("Risk Factors")

        for reason in risk["Risk Factors"]:
            st.warning(reason)

        st.subheader("Recommendations")

        for recommendation in risk["Recommendations"]:
            st.info(recommendation)

    else:

        st.info(
            "Risk assessment requires two satellite images."
        )

    # --------------------------------------
    # AI STATUS
    # --------------------------------------

    st.divider()
    st.header("🤖 Artificial Intelligence")

    ai_status = results["ai_status"]

    st.json(ai_status)

    if ai_status.get("trained"):
        st.success("AI model is trained and ready.")
    else:
        st.warning(
            "AI model is not trained. Prediction is currently "
            "unavailable through the unified engine."
        )

    # --------------------------------------
    # PDF REPORT
    # --------------------------------------

    st.divider()
    st.header("📄 Environmental Intelligence Report")

    if st.button("GENERATE PDF REPORT", type="primary"):

        try:

            report_data = {}

            for section, values in st.session_state.aether_summary.items():

                if isinstance(values, dict):

                    for key, value in values.items():

                        if isinstance(value, (int, float, str)):
                            report_data[
                                f"{section} - {key}"
                            ] = value

            generator = AETHERReportGenerator()

            pdf_data = generator.generate_report(
                statistics=report_data
            )

            st.session_state.aether_report = pdf_data

            st.success("PDF report generated successfully!")

        except Exception as error:

            st.error(f"Report generation failed: {error}")

    if st.session_state.aether_report:

        st.download_button(
            "⬇️ DOWNLOAD AETHER PDF REPORT",
            data=st.session_state.aether_report,
            file_name="AETHER_Environmental_Report.pdf",
            mime="application/pdf",
            use_container_width=True
        )


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.caption(
    "AETHER | Environmental Intelligence Platform | "
    "Command Center V1"
)
