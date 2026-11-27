
import streamlit as st
import numpy as np
import pandas as pd
import rasterio
import joblib
import tempfile
import os
import matplotlib.pyplot as plt

from satellite_engine import AETHERSatelliteEngine

st.set_page_config(
    page_title="AETHER | Earth Intelligence",
    page_icon="🌍",
    layout="wide"
)

# ==============================
# AETHER DASHBOARD DESIGN
# ==============================

st.markdown("""
<style>
.stApp {
    background-color: #07111f;
    color: white;
}
h1, h2, h3 {
    color: #55c8ff;
}
.metric-card {
    background: #12243a;
    padding: 18px;
    border-radius: 12px;
}
</style>
""", unsafe_allow_html=True)

st.title("🌍 AETHER")
st.subheader("Intelligent Earth Observation Platform")

st.markdown(
    "Satellite Intelligence | Environmental Analysis | Machine Learning"
)

st.divider()

# ==============================
# LOAD AI MODEL
# ==============================

@st.cache_resource
def load_model():
    return joblib.load("aether_model.pkl")

try:
    model = load_model()
    st.sidebar.success("AI Engine: Online")
except Exception as e:
    model = None
    st.sidebar.error(f"AI Model Error: {e}")

# ==============================
# SIDEBAR
# ==============================

st.sidebar.title("AETHER CONTROL CENTER")

st.sidebar.info(
    "Upload a satellite GeoTIFF image "
    "to start environmental analysis."
)

uploaded_file = st.sidebar.file_uploader(
    "Upload Satellite Image",
    type=["tif", "tiff"]
)

# ==============================
# MAIN ANALYSIS
# ==============================

if uploaded_file is None:

    st.info("Upload a satellite TIFF image to begin.")

    st.markdown("### Platform Modules")

    c1, c2, c3 = st.columns(3)

    c1.markdown("### 🛰️")
    c1.write("Satellite Image Processing")

    c2.markdown("### 🤖")
    c2.write("Artificial Intelligence")

    c3.markdown("### 🌱")
    c3.write("Environmental Monitoring")

else:

    temp_path = None

    try:

        with tempfile.NamedTemporaryFile(
            delete=False,
            suffix=".tif"
        ) as temp_file:

            temp_file.write(uploaded_file.getvalue())
            temp_path = temp_file.name

        # Load satellite image
        engine = AETHERSatelliteEngine()

        image_info = engine.load_image(temp_path)

        st.success("Satellite image loaded successfully!")

        # Image information
        st.markdown("## Satellite Image Information")

        c1, c2, c3, c4 = st.columns(4)

        c1.metric("Bands", image_info["bands"])
        c2.metric("Width", image_info["width"])
        c3.metric("Height", image_info["height"])
        c4.metric("CRS", image_info["crs"])

        st.write("Image Bounds:", image_info["bounds"])

        # Calculate NDVI
        st.markdown("## Vegetation Analysis")

        if image_info["bands"] < 4:
            st.error("This analysis requires at least 4 bands.")
            st.stop()

        ndvi = engine.calculate_ndvi(
            red_band=3,
            nir_band=4
        )

        stats = engine.get_statistics()

        c1, c2, c3 = st.columns(3)

        c1.metric(
            "Mean NDVI",
            f"{stats['Mean NDVI']:.3f}"
        )

        c2.metric(
            "Maximum NDVI",
            f"{stats['Maximum NDVI']:.3f}"
        )

        c3.metric(
            "Vegetation Pixels",
            f"{stats['Vegetation Pixels (%)']:.2f}%"
        )

        # NDVI map
        st.markdown("### Satellite Vegetation Map")

        fig = engine.plot_ndvi()
        st.pyplot(fig)
        plt.close(fig)

        # ==============================
        # AI PREDICTION
        # ==============================

        st.divider()

        st.markdown("## 🤖 AETHER AI Environmental Analysis")

        st.write(
            "Enter environmental measurements "
            "to analyze the satellite region."
        )

        col1, col2, col3 = st.columns(3)

        with col1:
            ndwi = st.number_input(
                "NDWI",
                min_value=-1.0,
                max_value=1.0,
                value=0.25,
                step=0.05
            )

        with col2:
            temperature = st.number_input(
                "Temperature (°C)",
                min_value=-50.0,
                max_value=60.0,
                value=26.0
            )

        with col3:
            rainfall = st.number_input(
                "Rainfall (mm)",
                min_value=0.0,
                max_value=1000.0,
                value=120.0
            )

        if st.button("RUN AI ANALYSIS", type="primary"):

            if model is None:
                st.error("AI model is unavailable.")
            else:

                features = pd.DataFrame([{
                    "NDVI": stats["Mean NDVI"],
                    "NDWI": ndwi,
                    "Temperature": temperature,
                    "Rainfall": rainfall
                }])

                prediction = model.predict(features)[0]

                probabilities = model.predict_proba(features)[0]

                confidence = np.max(probabilities) * 100

                st.success("AI Analysis Completed")

                st.markdown("### Environmental Classification")

                st.subheader(prediction)

                st.metric(
                    "Model Confidence",
                    f"{confidence:.2f}%"
                )

                st.caption(
                    "Experimental model confidence, "
                    "not validated real-world accuracy. "
                    "The current model was trained on synthetic data."
                )

                probability_data = pd.DataFrame({
                    "Environmental Class": model.classes_,
                    "Probability (%)": probabilities * 100
                })

                st.markdown("### Classification Probabilities")

                st.bar_chart(
                    probability_data.set_index(
                        "Environmental Class"
                    )
                )

        # ==============================
        # STATISTICS
        # ==============================

        with st.expander("View Full NDVI Statistics"):

            st.json(stats)

        st.divider()

        st.caption(
            "AETHER | Intelligent Earth Observation Platform"
        )

    except Exception as e:

        st.error(f"Analysis Error: {e}")

    finally:

        if temp_path and os.path.exists(temp_path):
            os.remove(temp_path)
