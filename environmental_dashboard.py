

import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import rasterio

from rasterio.io import MemoryFile

from environmental_engine import AETHEREnvironmentalEngine
from risk_engine import AETHERRiskEngine


# ==========================================
# AETHER ENVIRONMENTAL INTELLIGENCE
# ==========================================

st.set_page_config(
    page_title="AETHER | Environmental Intelligence",
    page_icon="🌍",
    layout="wide"
)

st.title("🌍 AETHER")
st.subheader("Environmental Intelligence Platform")
st.caption("Satellite Monitoring | AI | Environmental Risk")

st.divider()

# ==========================================
# SIDEBAR
# ==========================================

st.sidebar.title("AETHER SYSTEM")

st.sidebar.success("Satellite Engine")
st.sidebar.success("Water Intelligence")
st.sidebar.success("Vegetation Intelligence")
st.sidebar.success("Risk Assessment")

st.sidebar.markdown("""
### Modules

- Satellite Analysis
- Water Detection (NDWI)
- Vegetation Analysis (NDVI)
- Environmental Risk Assessment
""")

# ==========================================
# FILE UPLOAD
# ==========================================

st.header("Satellite Image Analysis")

uploaded_file = st.file_uploader(
    "Upload Multispectral GeoTIFF",
    type=["tif", "tiff"]
)

if uploaded_file is None:

    st.info("Upload a satellite image to begin.")

    st.markdown("""
    ### Available Intelligence

    🌊 Water Detection

    🌱 Vegetation Monitoring

    🛰️ Satellite Image Processing

    ⚠️ Environmental Risk Assessment

    📊 Environmental Statistics
    """)

else:

    try:

        with MemoryFile(uploaded_file.getvalue()) as memfile:

            with memfile.open() as src:

                band_count = src.count

                st.success("Satellite image loaded successfully!")

                col1, col2, col3 = st.columns(3)

                col1.metric("Image Width", src.width)
                col2.metric("Image Height", src.height)
                col3.metric("Number of Bands", band_count)

                st.write("### Image Information")

                st.write({
                    "CRS": str(src.crs),
                    "Dimensions": f"{src.width} x {src.height}",
                    "Bands": band_count,
                    "Data Type": str(src.dtypes[0])
                })

                if band_count < 3:
                    st.error("At least 3 bands are required.")
                    st.stop()

                st.divider()

                # ==================================
                # BAND CONFIGURATION
                # ==================================

                st.header("Spectral Band Configuration")

                band_options = list(range(1, band_count + 1))

                c1, c2, c3 = st.columns(3)

                red_band = c1.selectbox(
                    "Red Band",
                    band_options,
                    index=0
                )

                green_band = c2.selectbox(
                    "Green Band",
                    band_options,
                    index=min(1, band_count - 1)
                )

                nir_band = c3.selectbox(
                    "NIR Band",
                    band_options,
                    index=min(3, band_count - 1)
                )

                if len({red_band, green_band, nir_band}) != 3:
                    st.error("Select three different bands.")
                    st.stop()

                st.warning(
                    "Confirm band assignments from satellite metadata. "
                    "The selected NIR band must actually be near-infrared."
                )

                # ==================================
                # ANALYSIS BUTTON
                # ==================================

                analyze = st.button(
                    "RUN AETHER ANALYSIS",
                    type="primary",
                    width="stretch"
                )

                if analyze:

                    with st.spinner("Analyzing satellite imagery..."):

                        red = src.read(
                            red_band,
                            masked=True
                        ).astype("float32").filled(np.nan)

                        green = src.read(
                            green_band,
                            masked=True
                        ).astype("float32").filled(np.nan)

                        nir = src.read(
                            nir_band,
                            masked=True
                        ).astype("float32").filled(np.nan)

                        valid = (
                            np.isfinite(red) &
                            np.isfinite(green) &
                            np.isfinite(nir)
                        )

                        if not np.any(valid):
                            st.error("No valid pixels found.")
                            st.stop()

                        # Save arrays for later display
                        st.session_state["aether_red"] = red
                        st.session_state["aether_green"] = green
                        st.session_state["aether_nir"] = nir

                        # Environmental analysis
                        environmental_engine = (
                            AETHEREnvironmentalEngine()
                        )

                        results = environmental_engine.analyze(
                            red,
                            green,
                            nir
                        )

                        water_stats = results["Water Intelligence"]

                        vegetation_stats = results[
                            "Vegetation Intelligence"
                        ]

                        # Risk analysis
                        risk_engine = AETHERRiskEngine()

                        risk_results = risk_engine.assess(
                            water_stats,
                            vegetation_stats
                        )

                        # Save results
                        st.session_state["aether_results"] = results
                        st.session_state["aether_risk"] = risk_results

                    st.success("Analysis completed successfully!")

                # ==================================
                # DISPLAY SAVED RESULTS
                # ==================================

                if "aether_results" in st.session_state:

                    results = st.session_state["aether_results"]

                    water_stats = results["Water Intelligence"]

                    vegetation_stats = results[
                        "Vegetation Intelligence"
                    ]

                    risk_results = st.session_state["aether_risk"]

                    red = st.session_state["aether_red"]
                    green = st.session_state["aether_green"]
                    nir = st.session_state["aether_nir"]

                    # Recreate engines for map display
                    environmental_engine = AETHEREnvironmentalEngine()

                    environmental_engine.analyze(
                        red,
                        green,
                        nir
                    )

                    st.divider()

                    # ==================================
                    # OVERVIEW
                    # ==================================

                    st.header("Environmental Overview")

                    col1, col2, col3 = st.columns(3)

                    col1.metric(
                        "Water Coverage",
                        f"{water_stats['Water Coverage (%)']}%"
                    )

                    col2.metric(
                        "Vegetation Coverage",
                        f"{vegetation_stats['Vegetation Coverage (%)']}%"
                    )

                    col3.metric(
                        "Valid Pixels",
                        water_stats["Total Valid Pixels"]
                    )

                    # ==================================
                    # WATER
                    # ==================================

                    st.divider()

                    st.header("Water Intelligence (NDWI)")

                    for key, value in water_stats.items():
                        st.write(f"**{key}:** {value}")

                    water_fig = (
                        environmental_engine.water.plot_water_map()
                    )

                    st.pyplot(water_fig)
                    plt.close(water_fig)

                    # ==================================
                    # VEGETATION
                    # ==================================

                    st.divider()

                    st.header("Vegetation Intelligence (NDVI)")

                    for key, value in vegetation_stats.items():
                        st.write(f"**{key}:** {value}")

                    vegetation_fig = (
                        environmental_engine.vegetation.plot_vegetation_map()
                    )

                    st.pyplot(vegetation_fig)
                    plt.close(vegetation_fig)

                    # ==================================
                    # ENVIRONMENTAL RISK
                    # ==================================

                    st.divider()

                    st.header("Environmental Risk Assessment")

                    risk_col1, risk_col2 = st.columns(2)

                    risk_col1.metric(
                        "Experimental Risk Score",
                        f"{risk_results['Experimental Risk Score']}/100"
                    )

                    risk_col2.metric(
                        "Risk Classification",
                        risk_results["Risk Classification"]
                    )

                    st.write("### Risk Indicators")

                    st.write(
                        "Water Stress Indicator: "
                        f"{risk_results['Water Stress Indicator']}%"
                    )

                    st.write(
                        "Vegetation Stress Indicator: "
                        f"{risk_results['Vegetation Stress Indicator']}%"
                    )

                    st.progress(
                        min(
                            100,
                            max(
                                0,
                                int(
                                    risk_results[
                                        "Experimental Risk Score"
                                    ]
                                )
                            )
                        )
                    )

                    st.warning(
                        "This is an experimental screening score, "
                        "not a scientifically validated environmental "
                        "risk assessment."
                    )

                    st.success(
                        "AETHER Environmental Intelligence "
                        "Pipeline Completed!"
                    )

    except Exception as error:

        st.error(f"Processing Error: {error}")

# ==========================================
# FOOTER
# ==========================================

st.divider()

st.caption(
    "AETHER | Artificial Environmental & "
    "Terrestrial Habitat Evaluation and Research"
)
