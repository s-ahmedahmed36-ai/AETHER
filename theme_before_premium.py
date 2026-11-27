
import streamlit as st


def apply_aether_theme():

    st.markdown("""
    <style>

    /* =====================================================
       AETHER | GLOBAL VISUAL SYSTEM
       Image-based background + glass interface
    ====================================================== */

    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap');

    :root {
        --cyan: #22d3ee;
        --blue: #3b82f6;
        --violet: #8b5cf6;
        --green: #34d399;
        --orange: #fb923c;
        --text: #f1f5f9;
        --muted: #a9b8cf;
        --glass: rgba(8, 18, 38, 0.76);
        --border: rgba(125, 211, 252, 0.18);
    }

    /* MAIN BACKGROUND - ACTUAL IMAGE */

    .stApp {
        background-image:
            linear-gradient(
                110deg,
                rgba(3, 8, 20, 0.93),
                rgba(3, 13, 32, 0.82),
                rgba(5, 12, 28, 0.78)
            ),
            url("https://images.unsplash.com/photo-1614730321146-b6fa6a46bcb4?auto=format&fit=crop&w=2400&q=90");

        background-size: cover;
        background-position: center;
        background-attachment: fixed;
        background-repeat: no-repeat;

        color: var(--text);
        font-family: 'Inter', sans-serif;
    }

    /* APP CONTENT */

    .main .block-container {
        padding-top: 2rem;
        padding-bottom: 3rem;
        max-width: 1500px;
    }

    /* REMOVE DEFAULT HEADER */

    header[data-testid="stHeader"] {
        background: transparent;
    }

    /* SIDEBAR */

    section[data-testid="stSidebar"] {

        background:
            linear-gradient(
                180deg,
                rgba(5, 15, 35, 0.96),
                rgba(8, 20, 42, 0.88)
            );

        border-right: 1px solid rgba(34, 211, 238, 0.22);
        backdrop-filter: blur(25px);
    }

    section[data-testid="stSidebar"] > div {
        background: transparent;
    }

    section[data-testid="stSidebar"] * {
        color: #e5edf9;
    }

    /* SIDEBAR NAVIGATION */

    [data-testid="stSidebarNav"] {
        background: transparent;
    }

    section[data-testid="stSidebar"] hr {
        border-color: rgba(125, 211, 252, 0.12);
    }

    /* HEADINGS */

    h1, h2, h3, h4, h5 {
        font-family: 'Inter', sans-serif !important;
        color: #f8fafc !important;
        letter-spacing: -0.5px;
    }

    h1 {
        font-weight: 900 !important;
    }

    h2, h3 {
        font-weight: 750 !important;
    }

    p, label, li {
        color: #d6e3f5;
    }

    /* GLASS CARDS */

    div[data-testid="stMetric"] {

        background:
            linear-gradient(
                145deg,
                rgba(12, 35, 68, 0.82),
                rgba(8, 17, 38, 0.72)
            );

        border: 1px solid rgba(56, 189, 248, 0.24);
        border-radius: 18px;
        padding: 20px;

        backdrop-filter: blur(18px);

        box-shadow:
            0 8px 30px rgba(0, 0, 0, 0.22),
            inset 0 1px 0 rgba(255, 255, 255, 0.04);

        transition: 0.3s ease;
    }

    div[data-testid="stMetric"]:hover {

        border-color: rgba(34, 211, 238, 0.6);

        transform: translateY(-3px);

        box-shadow:
            0 12px 35px rgba(14, 165, 233, 0.13);
    }

    [data-testid="stMetricLabel"] {
        color: #b6c9e4 !important;
    }

    [data-testid="stMetricValue"] {
        color: #ffffff !important;
    }

    /* GLASS PANELS */

    div[data-testid="stVerticalBlockBorderWrapper"] {

        background:
            linear-gradient(
                145deg,
                rgba(9, 24, 48, 0.82),
                rgba(8, 15, 32, 0.72)
            );

        border: 1px solid rgba(125, 211, 252, 0.16);
        border-radius: 22px;

        backdrop-filter: blur(18px);

        box-shadow:
            0 12px 35px rgba(0, 0, 0, 0.2),
            inset 0 1px 0 rgba(255, 255, 255, 0.03);
    }

    /* BUTTONS */

    .stButton > button {

        background:
            linear-gradient(
                135deg,
                #0891b2,
                #2563eb,
                #7c3aed
            );

        color: white !important;

        border: 1px solid rgba(125, 211, 252, 0.25);
        border-radius: 12px;

        padding: 0.65rem 1.3rem;

        font-weight: 700;

        box-shadow:
            0 5px 18px rgba(37, 99, 235, 0.25);

        transition: all 0.25s ease;
    }

    .stButton > button:hover {

        transform: translateY(-2px);

        border-color: rgba(255, 255, 255, 0.4);

        box-shadow:
            0 8px 25px rgba(34, 211, 238, 0.3);
    }

    /* DOWNLOAD BUTTONS */

    .stDownloadButton > button {

        background: rgba(8, 30, 55, 0.85);

        color: white;

        border: 1px solid rgba(34, 211, 238, 0.35);
        border-radius: 12px;

        transition: 0.2s;
    }

    .stDownloadButton > button:hover {
        background: rgba(8, 145, 178, 0.35);
        border-color: var(--cyan);
    }

    /* INPUTS */

    .stTextInput input,
    .stTextArea textarea,
    .stNumberInput input,
    .stSelectbox div[data-baseweb="select"],
    .stMultiSelect div[data-baseweb="select"] {

        background: rgba(7, 20, 40, 0.85) !important;

        color: white !important;

        border: 1px solid rgba(125, 211, 252, 0.2) !important;

        border-radius: 12px !important;
    }

    /* FILE UPLOADER */

    [data-testid="stFileUploader"] {

        background: rgba(8, 20, 40, 0.65);

        border: 1px dashed rgba(34, 211, 238, 0.4);

        border-radius: 18px;

        padding: 10px;

        backdrop-filter: blur(12px);
    }

    [data-testid="stFileUploader"]:hover {
        border-color: rgba(139, 92, 246, 0.7);
    }

    /* TABS */

    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background: transparent;
    }

    .stTabs [data-baseweb="tab"] {

        background: rgba(8, 20, 40, 0.75);

        border-radius: 10px;

        border: 1px solid rgba(125, 211, 252, 0.15);

        color: #cbd5e1;
    }

    .stTabs [aria-selected="true"] {

        background: rgba(8, 145, 178, 0.2) !important;

        border-bottom: 2px solid #22d3ee !important;

        color: #67e8f9 !important;
    }

    /* EXPANDERS */

    [data-testid="stExpander"] {

        background: rgba(8, 20, 40, 0.76);

        border: 1px solid rgba(125, 211, 252, 0.17);

        border-radius: 15px;

        backdrop-filter: blur(12px);
    }

    /* ALERTS */

    [data-testid="stAlert"] {
        border-radius: 14px;
        backdrop-filter: blur(10px);
    }

    /* DATA TABLES */

    [data-testid="stDataFrame"] {

        border: 1px solid rgba(125, 211, 252, 0.18);

        border-radius: 15px;

        overflow: hidden;
    }

    /* PROGRESS */

    .stProgress > div > div > div > div {
        background: linear-gradient(90deg, #06b6d4, #3b82f6, #8b5cf6);
    }

    /* DIVIDER */

    hr {
        border-color: rgba(125, 211, 252, 0.12);
    }

    /* CUSTOM AETHER HERO */

    .aether-hero {

        position: relative;

        padding: 35px 35px 38px 35px;

        border-radius: 25px;

        overflow: hidden;

        background-image:

            linear-gradient(
                100deg,
                rgba(3, 10, 24, 0.96) 0%,
                rgba(3, 16, 38, 0.85) 42%,
                rgba(5, 16, 35, 0.35) 100%
            ),

            url("https://images.unsplash.com/photo-1614730321146-b6fa6a46bcb4?auto=format&fit=crop&w=1800&q=90");

        background-size: cover;

        background-position: center;

        border: 1px solid rgba(34, 211, 238, 0.3);

        box-shadow:
            0 15px 40px rgba(0, 0, 0, 0.3),
            inset 0 0 50px rgba(14, 165, 233, 0.05);

        margin-bottom: 25px;
    }

    .aether-hero h1 {

        font-size: 40px;

        font-weight: 900;

        background:
            linear-gradient(
                90deg,
                #ffffff,
                #67e8f9,
                #a78bfa
            );

        -webkit-background-clip: text;

        -webkit-text-fill-color: transparent;

        margin-bottom: 8px;
    }

    .aether-hero p {

        font-size: 16px;

        color: #cbd5e1;

        max-width: 700px;
    }

    .aether-label {

        display: inline-block;

        padding: 7px 14px;

        border-radius: 30px;

        background: rgba(34, 211, 238, 0.08);

        border: 1px solid rgba(34, 211, 238, 0.25);

        color: #67e8f9;

        font-size: 12px;

        font-weight: 700;

        letter-spacing: 2px;

        margin-bottom: 15px;
    }

    /* CUSTOM GLASS CARD */

    .aether-card {

        background:
            linear-gradient(
                145deg,
                rgba(12, 32, 60, 0.86),
                rgba(7, 17, 35, 0.8)
            );

        border: 1px solid rgba(125, 211, 252, 0.2);

        border-radius: 20px;

        padding: 23px;

        backdrop-filter: blur(18px);

        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.2);

        transition: 0.3s ease;
    }

    .aether-card:hover {

        border-color: rgba(34, 211, 238, 0.5);

        transform: translateY(-3px);
    }

    /* COLORED TEXT */

    .aether-cyan {
        color: #22d3ee !important;
    }

    .aether-violet {
        color: #a78bfa !important;
    }

    .aether-green {
        color: #34d399 !important;
    }

    .aether-orange {
        color: #fb923c !important;
    }

    /* FOOTER */

    footer {
        visibility: hidden;
    }

    /* SCROLLBAR */

    ::-webkit-scrollbar {
        width: 8px;
    }

    ::-webkit-scrollbar-track {
        background: rgba(3, 8, 20, 0.8);
    }

    ::-webkit-scrollbar-thumb {
        background: linear-gradient(#0891b2, #7c3aed);
        border-radius: 10px;
    }

    /* MOBILE */

    @media screen and (max-width: 768px) {

        .main .block-container {
            padding-left: 1rem;
            padding-right: 1rem;
        }

        .aether-hero {
            padding: 22px;
        }

        .aether-hero h1 {
            font-size: 28px;
        }

    }

    </style>
    """, unsafe_allow_html=True)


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

        <div style="
            margin-top:20px;
            color:#67e8f9;
            font-size:14px;
            font-weight:600;
            letter-spacing:1px;
        ">
            EXPLORE&nbsp;&nbsp; • &nbsp;&nbsp;
            ANALYZE&nbsp;&nbsp; • &nbsp;&nbsp;
            PROTECT
        </div>

    </div>
    """, unsafe_allow_html=True)
