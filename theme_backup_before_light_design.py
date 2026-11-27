import streamlit as st
from pathlib import Path
import base64


def get_local_image(filename):
    path = Path(__file__).parent / "assets" / filename
    if path.exists():
        encoded = base64.b64encode(path.read_bytes()).decode("utf-8")
        return f"data:image/jpeg;base64,{encoded}"
    return ""


def apply_aether_theme():

    earth_image = get_local_image("earth_hero.jpg")

    css = """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap');

    :root {
        --cyan: #0891b2;
        --blue: #2563eb;
        --violet: #7c3aed;
        --green: #059669;
        --orange: #ea580c;
        --text: #172554;
        --muted: #64748b;
        --border: rgba(100, 116, 139, .16);
    }

    /* GLOBAL BACKGROUND */

    .stApp {
        background:
            radial-gradient(ellipse at 5% 5%, rgba(34,211,238,.13), transparent 35%),
            radial-gradient(ellipse at 95% 15%, rgba(167,139,250,.15), transparent 35%),
            linear-gradient(135deg, #f8fbff 0%, #edf5ff 50%, #f7f4ff 100%);
        color: var(--text);
        font-family: 'Inter', sans-serif;
    }

    .main .block-container {
        max-width: 1550px;
        padding-top: 2rem;
        padding-bottom: 4rem;
    }

    /* HEADER */

    header[data-testid="stHeader"] {
        background: rgba(255,255,255,.75);
        backdrop-filter: blur(15px);
    }

    /* SIDEBAR */

    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #ffffff 0%, #eef5ff 100%);
        border-right: 1px solid #dbeafe;
        box-shadow: 5px 0 25px rgba(30,64,175,.04);
    }

    section[data-testid="stSidebar"] > div {
        background: transparent;
    }

    section[data-testid="stSidebar"] * {
        color: #243b63;
    }

    [data-testid="stSidebarNav"] {
        padding-top: 15px;
    }

    section[data-testid="stSidebar"] a {
        border-radius: 10px;
        transition: .2s ease;
    }

    section[data-testid="stSidebar"] a:hover {
        background: #e0f2fe;
        color: #0369a1;
    }

    section[data-testid="stSidebar"] hr {
        border-color: #dbeafe;
    }

    /* TYPOGRAPHY */

    h1, h2, h3, h4, h5 {
        font-family: 'Inter', sans-serif !important;
        color: #172554 !important;
        letter-spacing: -.6px;
    }

    h1 { font-weight: 900 !important; }
    h2, h3 { font-weight: 800 !important; }

    p, label, li {
        color: #475569;
    }

    /* METRICS */

    div[data-testid="stMetric"] {
        background: linear-gradient(145deg, #ffffff, #f0f9ff);
        border: 1px solid #dbeafe;
        border-radius: 20px;
        padding: 21px;
        box-shadow: 0 8px 25px rgba(30,64,175,.06);
        transition: .25s ease;
    }

    div[data-testid="stMetric"]:hover {
        transform: translateY(-4px);
        border-color: #67e8f9;
        box-shadow: 0 15px 35px rgba(8,145,178,.12);
    }

    [data-testid="stMetricLabel"] {
        color: #64748b !important;
    }

    [data-testid="stMetricValue"] {
        color: #1e3a8a !important;
        font-weight: 800;
    }

    /* CONTAINERS */

    div[data-testid="stVerticalBlockBorderWrapper"] {
        background: rgba(255,255,255,.88);
        border: 1px solid rgba(147,197,253,.4);
        border-radius: 22px;
        box-shadow: 0 10px 30px rgba(30,64,175,.055);
        backdrop-filter: blur(12px);
    }

    /* BUTTONS */

    .stButton > button,
    .stDownloadButton > button {
        background: linear-gradient(110deg, #0891b2, #2563eb, #7c3aed);
        color: white !important;
        border: none;
        border-radius: 12px;
        padding: 10px 22px;
        font-weight: 700;
        transition: all .25s ease;
        box-shadow: 0 6px 18px rgba(37,99,235,.18);
    }

    .stButton > button:hover,
    .stDownloadButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 10px 25px rgba(124,58,237,.25);
        border: none;
    }

    .stButton > button p,
    .stDownloadButton > button p {
        color: white !important;
    }

    /* INPUTS */

    .stTextInput input,
    .stNumberInput input,
    .stTextArea textarea,
    .stDateInput input {
        background: #ffffff !important;
        color: #1e293b !important;
        border: 1px solid #cbd5e1 !important;
        border-radius: 11px !important;
    }

    [data-baseweb="select"] > div {
        background: white;
        border-color: #cbd5e1;
        border-radius: 11px;
    }

    [data-baseweb="select"] * {
        color: #1e293b;
    }

    /* TABS */

    .stTabs [data-baseweb="tab-list"] {
        gap: 9px;
        border-bottom: 1px solid #dbeafe;
    }

    .stTabs [data-baseweb="tab"] {
        background: rgba(255,255,255,.75);
        border-radius: 10px 10px 0 0;
        color: #475569;
        font-weight: 700;
    }

    .stTabs [aria-selected="true"] {
        color: #2563eb !important;
        border-bottom: 3px solid #7c3aed;
    }

    /* DATAFRAMES */

    [data-testid="stDataFrame"] {
        border: 1px solid #dbeafe;
        border-radius: 15px;
        overflow: hidden;
    }

    /* ALERTS */

    [data-testid="stAlert"] {
        border-radius: 14px;
    }

    /* FILE UPLOADER */

    [data-testid="stFileUploader"] {
        background: rgba(255,255,255,.8);
        border: 1px dashed #93c5fd;
        border-radius: 18px;
        padding: 12px;
    }

    /* EXPANDERS */

    [data-testid="stExpander"] {
        background: rgba(255,255,255,.8);
        border: 1px solid #dbeafe;
        border-radius: 14px;
    }

    /* CUSTOM CARDS */

    .aether-card {
        background: linear-gradient(145deg, #ffffff, #eff6ff);
        border: 1px solid #dbeafe;
        border-radius: 20px;
        padding: 24px;
        box-shadow: 0 8px 25px rgba(30,64,175,.06);
        transition: .25s ease;
    }

    .aether-card:hover {
        border-color: #67e8f9;
        transform: translateY(-4px);
        box-shadow: 0 15px 35px rgba(37,99,235,.12);
    }

    .aether-cyan { color: #0891b2 !important; }
    .aether-violet { color: #7c3aed !important; }
    .aether-green { color: #059669 !important; }
    .aether-orange { color: #ea580c !important; }

    /* HERO */

    .aether-hero {
        position: relative;
        overflow: hidden;
        border-radius: 28px;
        padding: 48px;
        min-height: 290px;
        display: flex;
        flex-direction: column;
        justify-content: center;
        background:
            linear-gradient(100deg,
                rgba(8,20,55,.94),
                rgba(30,64,175,.78),
                rgba(91,33,182,.55)),
            var(--earth-image);
        background-size: cover;
        background-position: center;
        box-shadow: 0 20px 50px rgba(30,64,175,.18);
        border: 1px solid rgba(255,255,255,.3);
    }

    .aether-hero h1 {
        color: #ffffff !important;
        font-size: clamp(30px, 4vw, 52px);
        font-weight: 900 !important;
        margin: 12px 0;
    }

    .aether-hero p {
        color: #e0f2fe !important;
        font-size: 17px;
        max-width: 750px;
        line-height: 1.8;
    }

    .aether-label {
        display: inline-block;
        color: #a5f3fc;
        font-size: 12px;
        font-weight: 800;
        letter-spacing: 3px;
    }

    .aether-hero-footer {
        margin-top: 20px;
        color: #bae6fd;
        font-size: 13px;
        font-weight: 800;
        letter-spacing: 2px;
    }

    /* FOOTER AND SCROLLBAR */

    footer { visibility: hidden; }

    ::-webkit-scrollbar { width: 8px; }
    ::-webkit-scrollbar-track { background: #eff6ff; }
    ::-webkit-scrollbar-thumb {
        background: linear-gradient(#06b6d4, #8b5cf6);
        border-radius: 10px;
    }

    @media screen and (max-width: 768px) {
        .main .block-container {
            padding-left: 1rem;
            padding-right: 1rem;
        }

        .aether-hero {
            padding: 25px;
            min-height: 240px;
        }

        .aether-hero h1 { font-size: 30px; }
    }
    </style>
    """

    css = css.replace("__AETHER_EARTH_IMAGE__", earth_image)
    css = css.replace(
        "var(--earth-image)",
        f'url("{earth_image}")' if earth_image else "linear-gradient(120deg,#1e3a8a,#7c3aed)"
    )

    st.markdown(css, unsafe_allow_html=True)


def aether_header(
    title="AETHER",
    subtitle="Advanced Environmental & Geospatial Intelligence"
):
    st.markdown(f"""
    <div class="aether-hero">
        <div class="aether-label">
            AETHER INTELLIGENCE SYSTEM
        </div>

        <h1>{title}</h1>

        <p>{subtitle}</p>

        <div class="aether-hero-footer">
            EXPLORE &nbsp; • &nbsp; ANALYZE &nbsp; • &nbsp; PROTECT
        </div>
    </div>
    """, unsafe_allow_html=True)
