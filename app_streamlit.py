import streamlit as st

st.set_page_config(page_title="RateEdge Data Portal", page_icon="🔒", layout="centered")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@300;400;500;600;700&display=swap');
html, body, [class*="css"] { font-family: 'JetBrains Mono', monospace; }
.main { background: #020408; }
.block-container { padding-top: 8rem; }
.card {
    border: 1px solid #1e3450;
    border-radius: 6px;
    padding: 48px 56px;
    max-width: 520px;
    margin: 0 auto;
    text-align: center;
    background: #060c18;
}
.logo { color: #3a6080; font-size: 11px; font-weight: 700; letter-spacing: .25em; margin-bottom: 32px; }
.icon { font-size: 48px; margin-bottom: 24px; }
h1 { color: #ef4444; font-size: 14px; font-weight: 700; letter-spacing: .2em; margin-bottom: 16px; }
p { color: #4a7898; font-size: 12px; line-height: 1.8; margin-bottom: 32px; }
.btn {
    display: inline-block;
    background: rgba(20,50,80,.5);
    border: 1px solid #2e4e78;
    color: #5a96c8 !important;
    font-family: 'JetBrains Mono', monospace;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: .12em;
    padding: 10px 28px;
    border-radius: 3px;
    text-decoration: none !important;
}
.footer { margin-top: 32px; color: #243c54; font-size: 9px; letter-spacing: .1em; }
</style>

<div class="card">
    <div class="logo">RATEEDGE · DATA PORTAL</div>
    <div class="icon">🔒</div>
    <h1>ACCESS DENIED</h1>
    <p>This system is restricted to licensed users only.<br>Contact RateEdge to enquire about access.</p>
    <a class="btn" href="mailto:info@rateedge.au">CONTACT FOR LICENSING</a>
    <div class="footer">RATEEDGE DATA PORTAL · INDICATIVE ONLY</div>
</div>
""", unsafe_allow_html=True)
