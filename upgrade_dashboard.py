from pathlib import Path

p = Path("app.py")
s = p.read_text(encoding="utf-8")

start = s.find("# DASHBOARD")
end = s.find("# SYSTEM HEALTH")

if start == -1 or end == -1 or end <= start:
    raise SystemExit("Dashboard boundaries not found. No changes made.")

dashboard = r'''
# DASHBOARD
if page == "Dashboard":

    st.header("Intelligence Dashboard")
    st.caption("AETHER | Environmental & Geospatial Intelligence Command Center")

    st.markdown("""
    <style>
    .dash-card {
        border-radius: 20px;
        padding: 23px;
        min-height: 155px;
        margin-bottom: 10px;
        border: 1px solid rgba(255,255,255,.12);
        transition: .25s ease;
        box-shadow: 0 10px 30px rgba(0,0,0,.15);
    }
    .dash-card:hover {
        transform: translateY(-4px);
        border-color: rgba(255,255,255,.35);
    }
    .dash-cyan {
        background: linear-gradient(135deg,rgba(8,145,178,.25),rgba(15,30,50,.95));
        border-left: 4px solid #22d3ee;
    }
    .dash-violet {
        background: linear-gradient(135deg,rgba(124,58,237,.25),rgba(15,30,50,.95));
        border-left: 4px solid #a78bfa;
    }
    .dash-green {
        background: linear-gradient(135deg,rgba(5,150,105,.25),rgba(15,30,50,.95));
        border-left: 4px solid #34d399;
    }
    .dash-orange {
        background: linear-gradient(135deg,rgba(217,119,6,.25),rgba(15,30,50,.95));
        border-left: 4px solid #fbbf24;
    }
    .dash-pink {
        background: linear-gradient(135deg,rgba(219,39,119,.25),rgba(15,30,50,.95));
        border-left: 4px solid #f472b6;
    }
    .dash-blue {
        background: linear-gradient(135deg,rgba(37,99,235,.25),rgba(15,30,50,.95));
        border-left: 4px solid #60a5fa;
    }
    .dash-card h3 {
        margin: 0 0 12px 0;
        font-size: 20px;
        color: #f0f9ff;
    }
    .dash-card p {
        color: #c4d5e7;
        font-size: 14px;
        line-height: 1.6;
    }
    .dash-icon {
        font-size: 26px;
        margin-bottom: 12px;
    }
    .dash-label {
        font-size: 11px;
        letter-spacing: 2px;
        color: #9fb8d0;
        margin-bottom: 8px;
    }
    .dash-banner {
        border-radius: 18px;
        padding: 20px 24px;
        margin: 10px 0 25px 0;
        background: linear-gradient(110deg,rgba(34,211,238,.09),rgba(167,139,250,.09),rgba(52,211,153,.08));
        border: 1px solid rgba(255,255,255,.12);
    }
    </style>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="dash-banner">
        <div class="dash-label">MISSION CONTROL / OVERVIEW</div>
        <h3 style="margin:0;color:#eaf6ff;">Environmental Intelligence at a Glance</h3>
        <p style="margin:8px 0 0 0;">
        Integrated tools for satellite observation, spatial analysis,
        environmental monitoring and decision support.
        </p>
    </div>
    """, unsafe_allow_html=True)

    c1,c2,c3,c4 = st.columns(4)

    c1.metric("Platform Status","ONLINE")
    c2.metric("Core Modules","6")
    c3.metric("AI Interface","ACTIVE")
    c4.metric("System Version","1.0")

    st.divider()

    st.subheader("Intelligence Modules")

    cards = [
        ("🌐","Geospatial Intelligence",
         "Spatial processing, geographic information and mapping tools.",
         "dash-cyan"),
        ("🧠","AI Analysis",
         "AI interface for analytical workflows and model interaction.",
         "dash-violet"),
        ("🛰️","Earth Observation",
         "Satellite imagery exploration and observation workflows.",
         "dash-blue"),
        ("🌿","Environmental Analysis",
         "Environmental indicators and ecosystem monitoring.",
         "dash-green"),
        ("⚠️","Risk Intelligence",
         "Environmental risk evaluation and assessment tools.",
         "dash-orange"),
        ("🔔","Smart Alerts",
         "Alert evaluation and monitoring interfaces.",
         "dash-pink")
    ]

    for i in range(0,6,3):
        cols = st.columns(3)
        for j,col in enumerate(cols):
            icon,title,desc,cls = cards[i+j]
            with col:
                st.markdown(f"""
                <div class="dash-card {cls}">
                    <div class="dash-icon">{icon}</div>
                    <h3>{title}</h3>
                    <p>{desc}</p>
                </div>
                """,unsafe_allow_html=True)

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

    st.divider()

    st.subheader("Platform Overview")

    st.markdown("""
    <div class="dash-card dash-violet">
        <h3>AETHER Intelligence Platform</h3>
        <p>
        A research-oriented environmental intelligence platform combining
        AI interfaces, geospatial processing, Earth observation,
        change analysis and environmental risk assessment.
        Designed as an integrated workspace for exploring environmental
        information and analytical workflows.
        </p>
    </div>
    """,unsafe_allow_html=True)

'''

s = s[:start] + dashboard + "\n" + s[end:]
p.write_text(s, encoding="utf-8")

print("AETHER Dashboard upgraded successfully.")
