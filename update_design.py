
import re
from pathlib import Path

path = Path("app.py")
code = path.read_text(encoding="utf-8")

new_css = """
<style>
.stApp {
    background:
        radial-gradient(ellipse at 80% 0%, #123c50 0%, transparent 45%),
        linear-gradient(145deg, #06101d, #0b1c2d);
    color: #eaf4fa;
}
.block-container {
    padding-top: 2rem;
    max-width: 1450px;
}
h1, h2, h3 {
    color: #eaf4fa !important;
    font-weight: 700 !important;
}
[data-testid="stMetric"] {
    background: linear-gradient(145deg, #102b40, #163b50);
    border: 1px solid #1c6470;
    padding: 20px;
    border-radius: 16px;
    box-shadow: 0 8px 25px rgba(0,0,0,.18);
}
[data-testid="stMetricValue"] {
    color: #55e0ce !important;
}
[data-testid="stMetricLabel"] {
    color: #a9c4d5 !important;
}
section[data-testid="stSidebar"] {
    background: #081725;
    border-right: 1px solid #1b4057;
}
.stButton button {
    border-radius: 10px;
    font-weight: 700;
    transition: .2s ease;
}
.stButton button[kind="primary"] {
    background: linear-gradient(90deg, #00bfa6, #35b6e8);
    color: #061522;
    border: none;
}
.stButton button:hover {
    border-color: #55e0ce;
}
div[data-testid="stFileUploader"] {
    background: #10253a;
    border: 1px dashed #00bfa6;
    border-radius: 14px;
    padding: 12px;
}
.aether-hero {
    background: linear-gradient(120deg, #102b40, #0b1b2b);
    border: 1px solid #1b6471;
    border-radius: 22px;
    padding: 38px;
    margin-bottom: 25px;
    box-shadow: 0 12px 40px rgba(0,0,0,.25);
}
.hero-kicker {
    color: #55e0ce;
    font-size: 12px;
    letter-spacing: 4px;
    font-weight: bold;
}
.hero-title {
    color: #ffffff;
    font-size: 42px;
    font-weight: 800;
    margin: 12px 0;
}
.hero-description {
    color: #b6cbd9;
    font-size: 16px;
    line-height: 1.8;
}
.founder-card {
    background: #10283b;
    border: 1px solid #24566b;
    border-radius: 16px;
    padding: 22px;
    margin: 20px 0;
}
.founder-label {
    color: #55e0ce;
    letter-spacing: 2px;
    font-size: 11px;
    font-weight: bold;
}
hr {
    border-color: #24445b !important;
}
</style>
"""

css_pattern = r'<style>.*?</style>'
code, css_count = re.subn(
    css_pattern,
    lambda _: new_css,
    code,
    count=1,
    flags=re.S
)

new_header = '''
# HEADER
# ==========================================

st.markdown("""
<div class="aether-hero">
    <div class="hero-kicker">EARTH OBSERVATION • ARTIFICIAL INTELLIGENCE</div>
    <div class="hero-title">AETHER</div>
    <div class="hero-description">
        Global Environmental Intelligence Platform<br>
        Transforming satellite data into environmental insights,
        intelligent analysis and early warning.
    </div>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="founder-card">
    <div class="founder-label">PLATFORM LEADERSHIP</div>
    <h3>Founder &amp; Project Lead</h3>
    <p style="color:#b6cbd9">
        AETHER Research &amp; Development
    </p>
</div>
""", unsafe_allow_html=True)

st.divider()


# SESSION STATE
'''

header_pattern = r'# HEADER\s*.*?# SESSION STATE'
code, header_count = re.subn(
    header_pattern,
    lambda _: new_header,
    code,
    count=1,
    flags=re.S
)

if css_count != 1 or header_count != 1:
    raise SystemExit(
        f"Update stopped safely. CSS={css_count}, Header={header_count}"
    )

path.write_text(code, encoding="utf-8")
print("AETHER V2 visual redesign completed successfully.")

