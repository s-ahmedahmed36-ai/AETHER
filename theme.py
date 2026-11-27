
import streamlit as st


def apply_aether_background():

    st.markdown("""
    <style>

    /* AETHER FUTURISTIC BACKGROUND */

    .stApp {
        background:
            radial-gradient(
                ellipse at 15% 10%,
                rgba(0, 190, 255, 0.22),
                transparent 38%
            ),
            radial-gradient(
                ellipse at 85% 30%,
                rgba(120, 60, 255, 0.20),
                transparent 40%
            ),
            radial-gradient(
                ellipse at 50% 100%,
                rgba(0, 120, 180, 0.16),
                transparent 45%
            ),
            linear-gradient(
                135deg,
                #030817,
                #09172e,
                #071126,
                #030817
            );

        background-attachment: fixed;
    }

    /* MAIN CONTENT */

    [data-testid="stMain"] {
        background: transparent !important;
    }

    .block-container {
        background: rgba(5, 15, 35, 0.30);
        border: 1px solid rgba(0, 210, 255, 0.12);
        border-radius: 22px;
        padding-top: 2rem;
    }

    /* SIDEBAR */

    [data-testid="stSidebar"] {
        background: linear-gradient(
            180deg,
            #07172e,
            #030a18
        );
        border-right: 1px solid rgba(0, 210, 255, 0.2);
    }

    /* HEADINGS */

    h1, h2, h3 {
        color: #e7f7ff !important;
        font-weight: 800 !important;
    }

    p, label {
        color: #c5d9ed;
    }

    /* BUTTONS */

    .stButton > button {
        background: linear-gradient(
            120deg,
            #00c6ff,
            #1769d2,
            #753cf0
        );
        color: white !important;
        border: 1px solid rgba(0, 220, 255, .4);
        border-radius: 12px;
        font-weight: 750;
        transition: .3s ease;
    }

    .stButton > button:hover {
        transform: translateY(-3px);
        box-shadow: 0 5px 25px rgba(0, 190, 255, .35);
    }

    /* METRICS */

    [data-testid="stMetric"] {
        background: linear-gradient(
            145deg,
            rgba(9, 36, 67, .92),
            rgba(12, 19, 49, .88)
        );
        border: 1px solid rgba(0, 200, 255, .25);
        border-radius: 17px;
        padding: 18px;
    }

    [data-testid="stMetricValue"] {
        color: #21d9ff !important;
        font-weight: 900;
    }

    /* INPUTS */

    .stTextInput input,
    .stTextArea textarea,
    .stNumberInput input {
        background: rgba(8, 25, 48, .9);
        color: white !important;
        border: 1px solid rgba(0, 200, 255, .3);
        border-radius: 10px;
    }

    /* FILE UPLOADER */

    [data-testid="stFileUploader"] {
        background: rgba(8, 25, 48, .7);
        border: 1px dashed #168fca;
        border-radius: 15px;
        padding: 15px;
    }

    /* TABS */

    .stTabs [aria-selected="true"] {
        color: #00d9ff !important;
        border-bottom-color: #00d9ff !important;
    }

    /* SCROLLBAR */

    ::-webkit-scrollbar {
        width: 8px;
    }

    ::-webkit-scrollbar-thumb {
        background: #087fb9;
        border-radius: 10px;
    }

    </style>
    """, unsafe_allow_html=True)


def apply_aether_theme():
    apply_aether_background()
