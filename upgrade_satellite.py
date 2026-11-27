from pathlib import Path

p = Path("app.py")
s = p.read_text(encoding="utf-8")

start = s.find('elif page == "Satellite Analysis":')
end = s.find('elif page == "Change Detection":', start)

if start == -1 or end == -1:
    raise SystemExit("Page boundaries not found. No changes made.")

new_section = r'''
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

'''

s = s[:start] + new_section + "\n\n" + s[end:]
p.write_text(s, encoding="utf-8")

print("Satellite Analysis upgraded successfully.")
