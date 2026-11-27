from pathlib import Path

path = Path("D:/AETHER/app.py")
code = path.read_text(encoding="utf-8")

nav_marker = '        "Project Information"\n'
branch_marker = 'elif page == "Project Information":'

if "Change Detection" in code:
    raise SystemExit("Change Detection already exists.")

if nav_marker not in code or branch_marker not in code:
    raise SystemExit("Insertion markers not found.")

code = code.replace(
    nav_marker,
    '        "Change Detection",\n        "Project Information"\n',
    1
)

branch = '''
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

        except Exception as e:
            st.error(f"Comparison error: {e}")

    else:
        st.info(
            "Upload two GeoTIFF images to begin comparative analysis."
        )

'''

code = code.replace(branch_marker, branch + branch_marker, 1)

path.write_text(code, encoding="utf-8")

print("Change Detection page added successfully.")
