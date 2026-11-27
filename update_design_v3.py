from pathlib import Path
import re

p = Path("app.py")
s = p.read_text(encoding="utf-8")

css = r"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap');

:root {
    --cyan: #22d3ee;
    --blue: #60a5fa;
    --violet: #a78bfa;
    --green: #34d399;
    --amber: #fbbf24;
    --pink: #f472b6;
}

.stApp {
    background:
        radial-gradient(ellipse at 5% 5%, rgba(34,211,238,.12), transparent 35%),
        radial-gradient(ellipse at 95% 15%, rgba(167,139,250,.12), transparent 30%),
        radial-gradient(ellipse at 75% 95%, rgba(52,211,153,.08), transparent 35%),
        linear-gradient(135deg,#07111f,#0a1424 55%,#101528);
    color: #edf5ff;
    font-family: Inter, sans-serif;
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg,#080f1d,#101a30 55%,#111827);
    border-right: 1px solid rgba(96,165,250,.2);
}

[data-testid="stSidebar"] * {
    color: #dceaff !important;
}

h1,h2,h3,h4 {
    color: #eff8ff !important;
    font-weight: 800 !important;
    letter-spacing: -.5px;
}

p, label {
    color: #c1d2e5;
}

[data-testid="stMetric"] {
    background: linear-gradient(145deg,rgba(19,38,64,.95),rgba(13,24,43,.95));
    border: 1px solid rgba(96,165,250,.22);
    border-radius: 18px;
    padding: 20px;
    box-shadow: 0 12px 35px rgba(0,0,0,.22);
    transition: .3s ease;
}

[data-testid="stMetric"]:hover {
    transform: translateY(-4px);
    border-color: rgba(34,211,238,.5);
    box-shadow: 0 12px 30px rgba(34,211,238,.08);
}

[data-testid="stMetricLabel"] {
    color: #9db9d5 !important;
}

[data-testid="stMetricValue"] {
    color: #22d3ee !important;
    font-weight: 800 !important;
}

[data-testid="stHorizontalBlock"] [data-testid="stMetric"] {
    position: relative;
    overflow: hidden;
}

.stButton > button {
    background: linear-gradient(135deg,#0891b2,#2563eb,#7c3aed);
    color: white !important;
    border: 1px solid rgba(255,255,255,.12);
    border-radius: 12px;
    padding: .65rem 1.3rem;
    font-weight: 700;
    transition: all .25s ease;
}

.stButton > button:hover {
    transform: translateY(-2px);
    box-shadow: 0 8px 24px rgba(59,130,246,.3);
    border-color: rgba(255,255,255,.25);
}

[data-testid="stVerticalBlockBorderWrapper"] {
    background: rgba(15,28,47,.45);
    border: 1px solid rgba(96,165,250,.18);
    border-radius: 18px;
}

[data-testid="stExpander"] {
    border: 1px solid rgba(167,139,250,.2);
    border-radius: 14px;
    background: rgba(14,24,40,.5);
}

.stSlider, .stNumberInput {
    padding-top: 8px;
}

hr {
    border-color: rgba(96,165,250,.18);
}

.hero {
    position: relative;
    overflow: hidden;
    padding: 36px;
    background:
        radial-gradient(circle at 85% 20%,rgba(167,139,250,.18),transparent 35%),
        radial-gradient(circle at 15% 90%,rgba(34,211,238,.14),transparent 40%),
        linear-gradient(125deg,#10243c,#10182c 55%,#1a1733);
    border: 1px solid rgba(96,165,250,.25);
    border-radius: 24px;
    margin-bottom: 25px;
    box-shadow: 0 15px 50px rgba(0,0,0,.2);
}

.hero-title {
    font-size: 56px;
    font-weight: 900;
    letter-spacing: 6px;
    background: linear-gradient(90deg,#22d3ee,#60a5fa,#a78bfa,#34d399);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.hero-sub {
    font-size: 17px;
    color: #bdd6ee;
}

.tag {
    display: inline-block;
    background: linear-gradient(90deg,rgba(34,211,238,.12),rgba(167,139,250,.12));
    border: 1px solid rgba(34,211,238,.25);
    border-radius: 30px;
    padding: 7px 14px;
    color: #67e8f9;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 1px;
}

.section-card {
    background:
        linear-gradient(145deg,rgba(20,39,65,.9),rgba(12,22,39,.95));
    border: 1px solid rgba(167,139,250,.2);
    border-radius: 20px;
    padding: 24px;
    min-height: 155px;
    box-shadow: 0 10px 30px rgba(0,0,0,.15);
    transition: .25s ease;
}

.section-card:hover {
    transform: translateY(-3px);
    border-color: rgba(34,211,238,.35);
}

.section-card h3 {
    color: #67e8f9 !important;
}

[data-testid="stTabs"] button {
    color: #cbd5e1;
}

[data-testid="stTabs"] button[aria-selected="true"] {
    color: #22d3ee !important;
}

[data-testid="stAlert"] {
    border-radius: 14px;
}

footer {
    visibility: hidden;
}

#MainMenu {
    visibility: hidden;
}
</style>
"""

pattern = r'<style>.*?</style>'
if not re.search(pattern, s, flags=re.DOTALL):
    raise SystemExit("CSS block not found. No changes made.")

s = re.sub(pattern, css.strip(), s, count=1, flags=re.DOTALL)
p.write_text(s, encoding="utf-8")
print("AETHER premium CSS installed successfully.")
