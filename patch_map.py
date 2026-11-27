import pathlib

path = pathlib.Path("D:/AETHER/app.py")
code = path.read_text(encoding="utf-8")

marker = '    st.subheader("Platform Overview")'

addition = '''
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

'''

if marker not in code:
    raise SystemExit("Insertion point not found. No changes made.")

if "Geospatial Intelligence Map" in code:
    raise SystemExit("Map section already exists. No changes made.")

code = code.replace(marker, addition + marker, 1)
path.write_text(code, encoding="utf-8")

print("AETHER map section added successfully.")
