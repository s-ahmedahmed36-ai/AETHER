from pathlib import Path

path = Path("D:/AETHER/app.py")
code = path.read_text(encoding="utf-8")

nav_marker = '        "Project Information"\n'
branch_marker = 'elif page == "Project Information":'

if "Satellite Analysis" in code:
    raise SystemExit("Satellite Analysis already exists.")

if nav_marker not in code or branch_marker not in code:
    raise SystemExit("Insertion markers not found. No changes made.")

code = code.replace(
    nav_marker,
    '        "Satellite Analysis",\n        "Project Information"\n',
    1
)

branch = '''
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

'''

code = code.replace(branch_marker, branch + branch_marker, 1)
path.write_text(code, encoding="utf-8")

print("Satellite Analysis page added successfully.")
