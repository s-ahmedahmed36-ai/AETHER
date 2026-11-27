import streamlit as st
import rasterio
import numpy as np
import matplotlib.pyplot as plt

st.set_page_config(page_title="AETHER | Satellite Test", layout="wide")

st.title("AETHER | Satellite Image Analysis")
st.caption("Experimental raster analysis and visualization")

path = "satellite_test.tif"

try:
    with rasterio.open(path) as src:
        data = src.read(1)
        profile = src.profile
        crs = src.crs
        bounds = src.bounds
        nodata = src.nodata

    valid = np.isfinite(data)

    if nodata is not None:
        valid &= data != nodata

    pixels = data[valid]

    if pixels.size == 0:
        st.error("No valid pixel data found.")
        st.stop()

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Width", data.shape[1])
    col2.metric("Height", data.shape[0])
    col3.metric("Valid Pixels", f"{pixels.size:,}")
    col4.metric("Raster Bands", "1")

    st.subheader("Raster Information")

    st.write("CRS:", str(crs))
    st.write("Data type:", str(data.dtype))
    st.write("Bounds:", str(bounds))
    st.write("Minimum:", float(np.min(pixels)))
    st.write("Maximum:", float(np.max(pixels)))
    st.write("Mean:", float(np.mean(pixels)))
    st.write("Standard deviation:", float(np.std(pixels)))

    st.divider()

    st.subheader("Satellite Raster Visualization")

    fig, ax = plt.subplots(figsize=(10, 8))

    display_data = np.where(valid, data, np.nan)

    image = ax.imshow(display_data, cmap="viridis")
    ax.set_title("Raster Band Visualization")
    ax.set_xlabel("Pixel X")
    ax.set_ylabel("Pixel Y")
    fig.colorbar(image, ax=ax, label="Pixel Value")

    st.pyplot(fig)
    plt.close(fig)

    st.subheader("Pixel Value Distribution")

    fig, ax = plt.subplots(figsize=(10, 4))
    ax.hist(pixels, bins=50)
    ax.set_title("Raster Histogram")
    ax.set_xlabel("Pixel Value")
    ax.set_ylabel("Frequency")

    st.pyplot(fig)
    plt.close(fig)

    st.success("Raster analysis completed successfully.")

    st.warning(
        "This dataset contains one band only. "
        "NDVI and NDWI are not calculated."
    )

except Exception as e:
    st.error(f"Analysis failed: {e}")
