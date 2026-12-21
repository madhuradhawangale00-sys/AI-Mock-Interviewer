import streamlit as st


CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@500;600;700;800&display=swap');
:root {
  --bg:#f8f9fc;
  --surface:#ffffff;
  --text:#171923;
  --muted:#667085;
  --accent:#635bff;
  --accent-hover:#5145cd;
  --border:#e8eaf0;
  --soft:#f2f3ff;
}
.stApp { background:var(--bg); color:var(--text); font-family:"DM Sans",sans-serif; }
[data-testid="stHeader"], [data-testid="stToolbar"] { background:transparent; }
[data-testid="stSidebar"] { display:none; }
header { visibility:hidden; height:0; }
[data-testid="stMainBlockContainer"] { max-width:1180px; padding:0 28px 64px; }
.block-container { padding-top:20px; }

.app-topbar {
  max-width:1180px; height:68px; margin:12px 0 32px; padding:0 18px;
  display:flex; align-items:center; justify-content:space-between;
  background:rgba(255,255,255,.94); border:1px solid var(--border);
  border-radius:14px; box-shadow:0 8px 28px rgba(23,25,35,.06);
}
.app-brand { display:flex; align-items:center; gap:10px; text-decoration:none; }
.app-brand-mark {
  width:34px;height:34px;border-radius:10px;display:grid;place-items:center;
  color:white;background:var(--accent);font-family:"Manrope";font-weight:800;font-size:14px;
}
.app-brand-name { color:var(--text);font-family:"Manrope";font-weight:750;font-size:16px;text-decoration:none; }
.app-page-label { color:var(--muted); font-size:13px; font-weight:700; }

h1, h2, h3 { font-family:"Manrope",sans-serif; color:var(--text); letter-spacing:-.025em; }
.stMarkdown p, .stCaption, label, .stTextInput label, .stTextArea label { color:var(--muted); }
.stMarkdown strong { color:var(--text); }

[data-testid="stForm"], [data-testid="stVerticalBlockBorderWrapper"] {
  background:var(--surface); border:1px solid var(--border); border-radius:14px;
}
[data-testid="stTextInput"] input, [data-testid="stTextArea"] textarea {
  border:1px solid var(--border)!important; border-radius:9px!important;
  background:white!important; color:var(--text)!important;
}
[data-testid="stTextInput"] input:focus, [data-testid="stTextArea"] textarea:focus {
  border-color:var(--accent)!important; box-shadow:0 0 0 2px rgba(99,91,255,.12)!important;
}
[data-testid="stFileUploader"] section {
  background:white; border:1px dashed #cfd2df; border-radius:12px;
}
div[data-testid="stButton"] > button {
  border-radius:9px; height:42px; padding:0 18px;
  border:1px solid var(--border); background:white; color:var(--text);
  font-family:"DM Sans",sans-serif; font-weight:700; box-shadow:none;
  transition:.18s ease;
}
div[data-testid="stButton"] > button:hover {
  border-color:#cfcef8; color:var(--accent); transform:translateY(-1px);
  box-shadow:0 8px 20px rgba(23,25,35,.08);
}
div[data-testid="stButton"] > button[kind="primary"] {
  background:var(--accent); border-color:var(--accent); color:white;
  box-shadow:0 8px 18px rgba(99,91,255,.22);
}
div[data-testid="stButton"] > button[kind="primary"]:hover {
  background:var(--accent-hover); border-color:var(--accent-hover); color:white;
}
[data-testid="stProgress"] > div > div > div > div { background:var(--accent)!important; }
[data-testid="stAlert"] { border-radius:12px; border:1px solid var(--border); }
[data-testid="stExpander"] {
  background:white; border:1px solid var(--border)!important; border-radius:12px;
}
[data-testid="stMetric"] {
  background:white; border:1px solid var(--border); border-radius:14px; padding:18px;
}
iframe { border-radius:14px; border:1px solid var(--border)!important; }

@media (max-width:700px) {
  [data-testid="stMainBlockContainer"] { padding:0 14px 36px; }
  .app-topbar { margin-top:6px; }
  .app-page-label { display:none; }
}
</style>
"""


def apply_theme(page_label: str = ""):
    st.markdown(CSS, unsafe_allow_html=True)
    label = f'<span class="app-page-label">{page_label}</span>' if page_label else ""
    st.markdown(
        f"""
        <div class="app-topbar">
          <a class="app-brand" href="/" target="_self">
            <span class="app-brand-mark">AI</span>
            <span class="app-brand-name">AI Interviewer</span>
          </a>
          {label}
        </div>
        """,
        unsafe_allow_html=True,
    )
