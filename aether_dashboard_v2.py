
import streamlit as st
import numpy as np
import pandas as pd
import rasterio
import joblib
import tempfile
import os
import matplotlib.pyplot as plt

from satellite_engine import AETHERSatelliteEngine
from change_detection import AETHERChangeDetection

st.set_page_config(
    page_title="AETHER | Earth Intelligence",
    page_icon="🌍",
    layout="wide"
)

# =========================
# DESIGN
# =========================

st.markdown("""
<style>
.stApp {
    background-color: #07111f;
    color: white;
}
h1, h2, h3 {
    color: #55c8ff;
}
</style>
""", unsafe_allow_html=True)

st.title("🌍 AETHER")
st.subheader("Intelligent Earth Observation Platform")
st.caption(
    "Satellite Intelligence | Environmental Analysis | Machine Learning"
)

st.divider()

# =========================
# LOAD AI MODEL
# =========================

@st.cache_resource
def load_model():
    return joblib.load("aether_model.pkl")

try:
    model = load_model()
    st.sidebar.success("AI Engine: Online")
except Exception as error:
    model = None
    st.sidebar.error(f"AI Engine Error: {error}")

# =========================
# SIDEBAR
# =========================

st.sidebar.title("CONTROL CENTER")
st.sidebar.write("AETHER Satellite Monitoring System")

# =========================
# SATELLITE IMAGE UPLOAD
# =========================

st.header("🛰️ Satellite Image Analysis")

col1, col2 = st.columns(2)

with col1:
    before_file = st.file_uploader(
        "Upload OLD satellite image",
        type=["tif", "tiff"],
        key="before"
    )

with col2:
    after_file = st.file_uploader(
        "Upload NEW satellite image",
        type=["tif", "tiff"],
        key="after"
    )

st.divider()

# =========================
# ENVIRONMENTAL INPUTS
# =========================

st.header("Environmental Measurements")

c1, c2, c3 = st.columns(3)

with c1:
    ndwi = st.number_input(
        "NDWI",
        min_value=-1.0,
        max_value=1.0,
        value=0.25
    )

with c2:
    temperature = st.number_input(
        "Temperature (°C)",
        min_value=-50.0,
        max_value=60.0,
        value=26.0
    )

with c3:
    rainfall = st.number_input(
        "Rainfall (mm)",
        min_value=0.0,
        max_value=1000.0,
        value=120.0
    )

# =========================
# ANALYSIS FUNCTION
# =========================

def save_upload(uploaded_file):

    with tempfile.NamedTemporaryFile(
        delete=False,
        suffix=".tif"
    ) as temp:

        temp.write(uploaded_file.getvalue())
        return temp.name


def display_statistics(stats, title):

    st.subheader(title)

    a, b, c = st.columns(3)

    a.metric("Mean NDVI", f"{stats['Mean NDVI']:.3f}")

    b.metric(
        "Maximum NDVI",
        f"{stats['Maximum NDVI']:.3f}"
    )

    c.metric(
        "Vegetation Pixels",
        f"{stats['Vegetation Pixels (%)']:.2f}%"
    )


# =========================
# RUN ANALYSIS
# =========================

if st.button("RUN AETHER ANALYSIS", type="primary"):

    if before_file is None or after_file is None:

        st.warning("Please upload both satellite images.")

    else:

        temp_paths = []

        try:

            with st.spinner("Processing satellite images..."):

                before_path = save_upload(before_file)
                temp_paths.append(before_path)

                after_path = save_upload(after_file)
                temp_paths.append(after_path)

                # =========================
                # OLD IMAGE
                # =========================

                old_engine = AETHERSatelliteEngine()

                old_info = old_engine.load_image(before_path)

                old_ndvi = old_engine.calculate_ndvi(
                    red_band=3,
                    nir_band=4
                )

                old_stats = old_engine.get_statistics()

                # =========================
                # NEW IMAGE
                # =========================

                new_engine = AETHERSatelliteEngine()

                new_info = new_engine.load_image(after_path)

                new_ndvi = new_engine.calculate_ndvi(
                    red_band=3,
                    nir_band=4
                )

                new_stats = new_engine.get_statistics()

                # =========================
                # IMAGE INFORMATION
                # =========================

                st.success("Satellite images loaded successfully!")

                st.header("Image Information")

                a, b, c, d = st.columns(4)

                a.metric("Bands", new_info["bands"])
                b.metric("Width", new_info["width"])
                c.metric("Height", new_info["height"])
                d.metric("CRS", new_info["crs"])

                # =========================
                # NDVI COMPARISON
                # =========================

                st.header("🌱 Vegetation Comparison")

                display_statistics(
                    old_stats,
                    "Old Image Statistics"
                )

                display_statistics(
                    new_stats,
                    "New Image Statistics"
                )

                # =========================
                # CHANGE DETECTION
                # =========================

                st.divider()

                st.header("🌍 Environmental Change Detection")

                detector = AETHERChangeDetection()

                changes = detector.analyze(
                    before_path,
                    after_path
                )

                st.success("Change Detection Completed!")

                a, b, c = st.columns(3)

                a.metric(
                    "NDVI Change",
                    f"{changes['Mean NDVI Change']:.3f}"
                )

                b.metric(
                    "Vegetation Increase",
                    f"{changes['Vegetation Increase (%)']:.2f}%"
                )

                c.metric(
                    "Vegetation Decrease",
                    f"{changes['Vegetation Decrease (%)']:.2f}%"
                )

                # =========================
                # CHANGE MAP
                # =========================

                st.subheader("Satellite Change Map")

                fig = detector.plot_changes()

                st.pyplot(fig)

                plt.close(fig)

                # =========================
                # AI PREDICTION
                # =========================

                st.divider()

                st.header("🤖 AETHER AI Analysis")

                if model is not None:

                    features = pd.DataFrame([{
                        "NDVI": new_stats["Mean NDVI"],
                        "NDWI": ndwi,
                        "Temperature": temperature,
                        "Rainfall": rainfall
                    }])

                    prediction = model.predict(features)[0]

                    probabilities = model.predict_proba(
                        features
                    )[0]

                    confidence = np.max(probabilities) * 100

                    st.subheader("Environmental Classification")

                    st.success(prediction)

                    st.metric(
                        "Model Confidence",
                        f"{confidence:.2f}%"
                    )

                    probability_data = pd.DataFrame({
                        "Class": model.classes_,
                        "Probability": probabilities * 100
                    })

                    st.bar_chart(
                        probability_data.set_index("Class")
                    )

                    st.caption(
                        "Experimental model trained on synthetic data. "
                        "Predictions are not validated environmental findings."
                    )

                else:

                    st.error("AI model is unavailable.")

                st.divider()

                st.success("AETHER ANALYSIS FINISHED")

        except Exception as error:

            st.error(f"Analysis Error: {error}")

        finally:

            for path in temp_paths:

                if os.path.exists(path):
                    os.remove(path)


else:

    st.info(
        "Upload two satellite images and click RUN AETHER ANALYSIS."
    )

st.divider()

st.caption(
    "AETHER | Intelligent Earth Observation Platform"
)
