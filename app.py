import streamlit as st
from database.database import initialize
from services.auth_service import authenticate, create_user


st.set_page_config(
    page_title="AI Interviewer",
    page_icon="🎤",
    layout="wide",
    initial_sidebar_state="collapsed",
)
initialize()


CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@500;600;700;800&display=swap');

:root {
  --bg: #f8f9fc;
  --surface: #ffffff;
  --text: #171923;
  --muted: #667085;
  --accent: #635bff;
  --accent-hover: #5145cd;
  --border: #e8eaf0;
  --soft: #f2f3ff;
}

html { scroll-behavior: smooth; }
.stApp { background: var(--bg); color: var(--text); font-family: "DM Sans", sans-serif; }
[data-testid="stHeader"], [data-testid="stToolbar"] { background: transparent; }
[data-testid="stSidebar"] { display: none; }
[data-testid="stMainBlockContainer"] {
  max-width: 1180px;
  padding: 0 28px 64px;
}
.block-container { padding-top: 0; }
header { visibility: hidden; height: 0; }
.main .block-container { max-width: 1180px; }

.landing-nav {
  position: sticky;
  top: 12px;
  z-index: 100;
  height: 68px;
  margin: 12px auto 18px;
  display: flex;
  align-items: center;
  background: rgba(255,255,255,.92);
  border: 1px solid var(--border);
  border-radius: 14px;
  box-shadow: 0 8px 28px rgba(23,25,35,.06);
  backdrop-filter: blur(16px);
  padding: 0 18px;
}
.brand-wrap { display:flex; align-items:center; gap:10px; white-space:nowrap; }
.brand-mark {
  width:34px; height:34px; border-radius:10px;
  display:grid; place-items:center; color:white;
  background:var(--accent); box-shadow:0 6px 16px rgba(99,91,255,.25);
  font-family:"Manrope",sans-serif; font-weight:800; font-size:14px;
}
.brand-name { font-family:"Manrope",sans-serif; font-weight:750; font-size:16px; color:var(--text); }
.nav-links { display:flex; justify-content:center; gap:28px; }
.nav-links a {
  color:#4a4d59; text-decoration:none; font-size:14px; font-weight:600;
  transition:.2s ease;
}
.nav-links a:hover { color:var(--accent); }

.nav-action { display:flex; justify-content:flex-end; }
[data-testid="stColumn"] { align-items: center; }
div[data-testid="stButton"] > button {
  border-radius:9px; height:42px; padding:0 18px;
  border:1px solid var(--border); background:white; color:var(--text);
  font-family:"DM Sans",sans-serif; font-weight:700;
  box-shadow:none; transition:.18s ease;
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

/* Keep popover triggers aligned with the landing-page accent. */
[data-testid="stPopover"] > button,
[data-testid="stPopoverButton"] {
  height:42px;
  border-radius:9px;
  border:1px solid var(--accent) !important;
  background:var(--accent) !important;
  color:white !important;
  font-family:"DM Sans",sans-serif;
  font-weight:700;
  box-shadow:0 8px 18px rgba(99,91,255,.22);
}
[data-testid="stPopover"] > button:hover,
[data-testid="stPopoverButton"]:hover {
  border-color:var(--accent-hover) !important;
  background:var(--accent-hover) !important;
  color:white !important;
}

.hero {
  display:grid; grid-template-columns:1.02fr .98fr; gap:68px;
  align-items:center; min-height:610px; padding:58px 0 74px;
}
.eyebrow {
  display:inline-flex; align-items:center; gap:8px;
  color:var(--accent); background:#efefff; border:1px solid #dfdefe;
  border-radius:999px; padding:7px 11px; font-size:11px;
  font-weight:800; letter-spacing:.12em;
}
.eyebrow-dot { width:6px; height:6px; border-radius:50%; background:var(--accent); }
h1.hero-title {
  font-family:"Manrope",sans-serif; color:var(--text);
  font-size:64px; line-height:.98; letter-spacing:-.045em;
  margin:22px 0 24px; font-weight:800;
}
.hero-title span { color:var(--accent); display:block; }
.hero-copy { color:var(--muted); font-size:18px; line-height:1.65; max-width:600px; }
.hero-actions { display:flex; gap:12px; margin-top:30px; align-items:center; flex-wrap:wrap; }
.secondary-link {
  display:inline-flex; height:42px; align-items:center; text-decoration:none;
  color:var(--text); border:1px solid var(--border); background:white;
  border-radius:9px; padding:0 18px; font-weight:700; font-size:14px;
  transition:.18s ease;
}
.secondary-link:hover { border-color:#c9c8f7; color:var(--accent); transform:translateY(-1px); }

.preview-shell {
  border:1px solid var(--border); border-radius:18px; background:white;
  padding:12px; box-shadow:0 28px 70px rgba(23,25,35,.12);
  transform:rotate(.15deg);
}
.preview-app {
  border:1px solid #eceef4; border-radius:12px; overflow:hidden; background:#fbfbfd;
}
.preview-top {
  height:44px; display:flex; align-items:center; gap:7px;
  border-bottom:1px solid #eceef4; padding:0 14px; background:white;
}
.preview-dot { width:7px; height:7px; border-radius:50%; background:#d7d9e1; }
.preview-grid { display:grid; grid-template-columns:1fr 158px; min-height:410px; }
.preview-main { padding:22px; background:white; }
.preview-side { border-left:1px solid #eceef4; background:#fafafe; padding:18px 14px; }
.preview-label { color:#888ca0; font-size:10px; letter-spacing:.12em; font-weight:800; text-transform:uppercase; }
.preview-title { font-family:"Manrope"; font-size:15px; font-weight:750; margin-top:5px; }
.progress-track { height:5px; border-radius:99px; background:#eceef7; margin:18px 0 22px; overflow:hidden; }
.progress-fill { width:62%; height:100%; border-radius:99px; background:var(--accent); }
.ai-card { border:1px solid #e7e8ef; border-radius:12px; padding:15px; background:#fff; }
.ai-head { display:flex; align-items:center; gap:9px; font-size:12px; font-weight:750; }
.ai-avatar { width:28px; height:28px; border-radius:8px; background:#efefff; color:var(--accent); display:grid; place-items:center; font-size:11px; }
.question { color:#363844; font-size:13px; line-height:1.55; margin:13px 0 16px; }
.answer-preview { border:1px solid #eceef4; border-radius:9px; padding:10px; color:#9b9daa; font-size:11px; }
.side-score { text-align:center; border:1px solid #eceef4; border-radius:11px; background:white; padding:14px 8px; }
.score-ring {
  width:66px; height:66px; border-radius:50%; margin:10px auto;
  display:grid; place-items:center; color:var(--accent); font-family:"Manrope"; font-weight:800;
  background:radial-gradient(circle,#fff 58%,transparent 59%),conic-gradient(var(--accent) 0 78%,#eceef7 78%);
  border:1px solid #eceef4;
}
.resume-mini { margin-top:13px; border:1px solid #eceef4; border-radius:10px; background:white; padding:11px; }
.resume-line { height:5px; background:#eceef4; border-radius:10px; margin-top:8px; }

.anchor { scroll-margin-top:92px; }
.highlights {
  display:grid; grid-template-columns:repeat(4,1fr); border-top:1px solid var(--border);
  border-bottom:1px solid var(--border); background:rgba(255,255,255,.55);
  margin:0 -28px 90px; padding:20px 28px;
}
.highlight { display:flex; align-items:center; justify-content:center; gap:10px; color:#454854; font-size:13px; font-weight:700; }
.highlight-icon { width:28px; height:28px; border-radius:8px; display:grid; place-items:center; background:#efefff; color:var(--accent); font-size:12px; }

.section-head { text-align:center; max-width:760px; margin:0 auto 44px; }
.section-kicker { color:var(--accent); font-size:12px; font-weight:800; letter-spacing:.12em; text-transform:uppercase; }
.section-head h2 { font-family:"Manrope"; font-size:42px; letter-spacing:-.035em; margin:10px 0 12px; line-height:1.12; }
.section-head p { color:var(--muted); font-size:16px; line-height:1.65; }

.feature-grid { display:grid; grid-template-columns:repeat(3,1fr); gap:16px; margin-bottom:100px; }
.feature-card {
  min-height:210px; background:white; border:1px solid var(--border); border-radius:14px;
  padding:24px; transition:.22s ease;
}
.feature-card:hover { transform:translateY(-4px); box-shadow:0 18px 40px rgba(23,25,35,.08); border-color:#dcdcff; }
.feature-icon {
  width:40px; height:40px; border-radius:11px; background:var(--soft); color:var(--accent);
  display:grid; place-items:center; margin-bottom:18px; font-family:"Manrope"; font-weight:800;
}
.feature-card h3 { font-family:"Manrope"; font-size:17px; margin:0 0 8px; }
.feature-card p { color:var(--muted); font-size:14px; line-height:1.65; margin:0; }

.steps { display:grid; grid-template-columns:repeat(4,1fr); gap:18px; margin-bottom:100px; position:relative; }
.step { position:relative; background:white; border:1px solid var(--border); border-radius:14px; padding:22px; min-height:178px; }
.step:not(:last-child)::after {
  content:""; position:absolute; width:22px; height:1px; background:#cfd2df; right:-21px; top:38px;
}
.step-number { color:var(--accent); font-family:"Manrope"; font-size:12px; font-weight:800; letter-spacing:.12em; }
.step h3 { font-family:"Manrope"; font-size:16px; margin:17px 0 8px; }
.step p { color:var(--muted); font-size:13px; line-height:1.6; margin:0; }

.showcase-grid { display:grid; grid-template-columns:1fr 1fr; gap:18px; margin-bottom:100px; }
.showcase-card { background:white; border:1px solid var(--border); border-radius:16px; padding:22px; overflow:hidden; }
.showcase-card h3 { font-family:"Manrope"; font-size:22px; margin:7px 0 7px; }
.showcase-card > p { color:var(--muted); font-size:14px; }
.mode-tag { color:var(--accent); font-size:11px; font-weight:800; letter-spacing:.12em; }
.chat-preview { height:190px; background:#fafafe; border:1px solid #eceef4; border-radius:12px; margin:18px 0; padding:16px; }
.chat-bubble { max-width:78%; border-radius:10px 10px 10px 3px; background:#efefff; color:#464759; padding:10px 12px; font-size:12px; line-height:1.45; }
.chat-answer { max-width:68%; margin:12px 0 0 auto; border:1px solid #eceef4; background:white; border-radius:10px 10px 3px 10px; padding:10px 12px; color:#77798a; font-size:12px; }
.video-preview { height:190px; background:#171923; border-radius:12px; margin:18px 0; display:grid; place-items:center; color:white; position:relative; overflow:hidden; }
.video-person { width:76px; height:76px; border-radius:50%; background:#8f8afa; display:grid; place-items:center; font-family:"Manrope"; font-weight:800; box-shadow:0 0 0 14px rgba(255,255,255,.06); }
.video-status { position:absolute; left:14px; top:13px; font-size:10px; color:#dcdde5; }

.cta-section {
  margin-bottom:72px; border:1px solid #dcdbff; border-radius:18px;
  background:linear-gradient(135deg,#f0efff 0%,#fafaff 70%);
  padding:64px 30px; text-align:center;
}
.cta-section h2 { font-family:"Manrope"; font-size:42px; letter-spacing:-.035em; margin:0 0 12px; }
.cta-section p { color:var(--muted); margin:0 0 26px; }

.landing-footer { border-top:1px solid var(--border); padding:32px 0 12px; }
.footer-grid { display:grid; grid-template-columns:2fr 1fr 1fr 1fr; gap:32px; }
.footer-brand p { color:var(--muted); font-size:13px; line-height:1.6; max-width:300px; }
.footer-col h4 { font-family:"Manrope"; font-size:13px; margin:4px 0 12px; }
.footer-col a { display:block; color:var(--muted); text-decoration:none; font-size:13px; margin:8px 0; }
.footer-col a:hover { color:var(--accent); }
.copyright { color:#989baa; font-size:12px; border-top:1px solid var(--border); margin-top:28px; padding-top:18px; }

@media (max-width: 900px) {
  [data-testid="stMainBlockContainer"] { padding:0 18px 44px; }
  .landing-nav { top:6px; height:auto; min-height:64px; }
  .nav-links { display:none; }
  .hero { grid-template-columns:1fr; gap:36px; padding-top:38px; }
  h1.hero-title { font-size:48px; }
  .preview-grid { grid-template-columns:1fr 140px; }
  .highlights { grid-template-columns:repeat(2,1fr); gap:16px; margin-left:-18px; margin-right:-18px; }
  .feature-grid { grid-template-columns:repeat(2,1fr); }
  .steps { grid-template-columns:repeat(2,1fr); }
  .step:not(:last-child)::after { display:none; }
  .showcase-grid { grid-template-columns:1fr; }
  .footer-grid { grid-template-columns:1fr 1fr; }
}

@media (max-width: 600px) {
  [data-testid="stMainBlockContainer"] { padding:0 14px 36px; }
  .brand-name { display:none; }
  h1.hero-title { font-size:40px; }
  .hero-copy { font-size:16px; }
  .preview-grid { grid-template-columns:1fr; }
  .preview-side { display:none; }
  .highlights { grid-template-columns:1fr; margin-left:-14px; margin-right:-14px; }
  .highlight { justify-content:flex-start; padding-left:18px; }
  .feature-grid, .steps { grid-template-columns:1fr; }
  .section-head h2, .cta-section h2 { font-size:34px; }
  .footer-grid { grid-template-columns:1fr; }
}
</style>
"""


st.markdown(CSS, unsafe_allow_html=True)


nav_left, nav_center, nav_right = st.columns([1.15, 2.4, 1])
with nav_left:
    st.markdown(
        '<div class="landing-nav" style="margin:0;position:relative;top:0;height:68px;">'
        '<div class="brand-wrap"><div class="brand-mark">AI</div><div class="brand-name">AI Interviewer</div></div>'
        '</div>',
        unsafe_allow_html=True,
    )
with nav_center:
    st.markdown(
        '<div class="landing-nav" style="margin:0;position:relative;top:0;height:68px;justify-content:center;padding:0;">'
        '<nav class="nav-links"><a href="#home">Home</a><a href="#features">Features</a>'
        '<a href="#how-it-works">How It Works</a><a href="#about">About</a></nav></div>',
        unsafe_allow_html=True,
    )
with nav_right:
    if st.session_state.get("authenticated_user"):
        st.caption(f"Signed in as {st.session_state['authenticated_user']}")
        if st.button("Log out", key="nav_logout", use_container_width=True):
            st.session_state.pop("authenticated_user", None)
            st.rerun()
    else:
        with st.popover("Login", use_container_width=True):
            login_tab, signup_tab = st.tabs(["Log in", "Create account"])
            with login_tab:
                login_username = st.text_input("Username", key="login_username")
                login_password = st.text_input(
                    "Password", type="password", key="login_password"
                )
                if st.button("Log in", type="primary", key="login_submit", use_container_width=True):
                    success, message = authenticate(login_username, login_password)
                    if success:
                        st.session_state["authenticated_user"] = message
                        st.rerun()
                    else:
                        st.error(message)
            with signup_tab:
                signup_username = st.text_input("Choose a username", key="signup_username")
                signup_password = st.text_input(
                    "Choose a password", type="password", key="signup_password"
                )
                if st.button("Create account", key="signup_submit", use_container_width=True):
                    success, message = create_user(signup_username, signup_password)
                    if success:
                        st.success(message)
                    else:
                        st.error(message)


st.markdown('<div id="home" class="anchor"></div>', unsafe_allow_html=True)
hero_left, hero_right = st.columns([1.02, .98], gap="large")
with hero_left:
    st.markdown(
        """
        <div class="eyebrow"><span class="eyebrow-dot"></span>AI-POWERED INTERVIEW PREPARATION</div>
        <h1 class="hero-title">Prepare Smarter.<span>Interview Better. Get Hired.</span></h1>
        <p class="hero-copy">Your personal AI interview coach. Practise role-specific interviews, get instant feedback, and build the confidence to perform at your best.</p>
        """,
        unsafe_allow_html=True,
    )
    hero_primary, hero_secondary = st.columns([1, 1], gap="small")
    with hero_primary:
        if st.button("Start Your Interview →", type="primary", key="hero_primary", use_container_width=True):
            st.switch_page("pages/1_Candidate_Details.py")
    with hero_secondary:
        st.markdown('<a class="secondary-link" href="#features" style="justify-content:center;width:100%;box-sizing:border-box;">Explore Features</a>', unsafe_allow_html=True)
with hero_right:
    st.markdown(
        """
        <div class="preview-shell">
        <div class="preview-app">
          <div class="preview-top"><span class="preview-dot"></span><span class="preview-dot"></span><span class="preview-dot"></span></div>
          <div class="preview-grid">
            <div class="preview-main">
              <div class="preview-label">Live interview</div>
              <div class="preview-title">Mock interview session</div>
              <div class="progress-track"><div class="progress-fill"></div></div>
              <div class="ai-card">
                <div class="ai-head"><div class="ai-avatar">AI</div> AI Interviewer</div>
                <div class="question">Can you describe a project you are proud of and explain the choices you made?</div>
                <div class="answer-preview">Type or speak your answer...</div>
              </div>
            </div>
            <aside class="preview-side">
              <div class="preview-label">Session</div>
              <div class="side-score"><div style="font-size:10px;color:#888ca0">Performance</div><div class="score-ring">78</div></div>
              <div class="resume-mini"><div class="preview-label">Resume</div><div class="resume-line" style="width:88%"></div><div class="resume-line" style="width:68%"></div><div class="resume-line" style="width:78%"></div></div>
            </aside>
          </div>
        </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


st.markdown(
    """
    <div class="highlights">
      <div class="highlight"><span class="highlight-icon">R</span>Resume-Based Questions</div>
      <div class="highlight"><span class="highlight-icon">AI</span>AI-Powered Evaluation</div>
      <div class="highlight"><span class="highlight-icon">M</span>Text &amp; Video Interviews</div>
      <div class="highlight"><span class="highlight-icon">P</span>Personalised Feedback</div>
    </div>
    """,
    unsafe_allow_html=True,
)


st.markdown('<div id="features" class="anchor"></div>', unsafe_allow_html=True)
st.markdown(
    """
    <section class="section-head">
      <div class="section-kicker">Platform capabilities</div>
      <h2>Everything You Need to Ace Your Next Interview</h2>
      <p>One platform to prepare, practise, and improve your interview performance.</p>
    </section>
    <div class="feature-grid">
      <article class="feature-card"><div class="feature-icon">01</div><h3>Smart Resume Analysis</h3><p>AI analyses your resume to understand your skills, projects, and experience.</p></article>
      <article class="feature-card"><div class="feature-icon">02</div><h3>Personalised Questions</h3><p>Get interview questions tailored to your selected job role and resume.</p></article>
      <article class="feature-card"><div class="feature-icon">03</div><h3>Text-Based Interviews</h3><p>Practise through an interactive AI-powered conversation.</p></article>
      <article class="feature-card"><div class="feature-icon">04</div><h3>AI Video Interviews</h3><p>Experience a virtual interviewer powered by Beyond Presence.</p></article>
      <article class="feature-card"><div class="feature-icon">05</div><h3>Intelligent Evaluation</h3><p>Receive answer-wise scores and meaningful feedback.</p></article>
      <article class="feature-card"><div class="feature-icon">06</div><h3>Performance Insights</h3><p>Identify your strengths and areas that need improvement.</p></article>
    </div>
    """,
    unsafe_allow_html=True,
)


st.markdown('<div id="how-it-works" class="anchor"></div>', unsafe_allow_html=True)
st.markdown(
    """
    <section class="section-head">
      <div class="section-kicker">How it works</div>
      <h2>Your Interview Preparation, Simplified.</h2>
      <p>A focused four-step workflow from profile to actionable feedback.</p>
    </section>
    <div class="steps">
      <article class="step"><div class="step-number">01</div><h3>Enter Your Details</h3><p>Tell us your name and target job role.</p></article>
      <article class="step"><div class="step-number">02</div><h3>Upload Your Resume</h3><p>Let AI understand your skills and experience.</p></article>
      <article class="step"><div class="step-number">03</div><h3>Choose Your Interview Mode</h3><p>Select text or video interview.</p></article>
      <article class="step"><div class="step-number">04</div><h3>Get Your Performance Report</h3><p>Receive scores, feedback, and improvement suggestions.</p></article>
    </div>
    """,
    unsafe_allow_html=True,
)


st.markdown(
    """
    <section class="section-head">
      <div class="section-kicker">Choose your format</div>
      <h2>Practice in a Way That Works for You.</h2>
      <p>Use the format that matches how you want to prepare.</p>
    </section>
    """,
    unsafe_allow_html=True,
)

showcase_text, showcase_video = st.columns(2)
with showcase_text:
    st.markdown(
        """
        <article class="showcase-card">
          <div class="mode-tag">TEXT INTERVIEW</div>
          <h3>Structured conversation practice</h3>
          <p>Interactive chat, role-specific questions, and immediate answer evaluation.</p>
          <div class="chat-preview">
            <div class="chat-bubble">Explain the difference between a list and a tuple.</div>
            <div class="chat-answer">A list is mutable, while a tuple is immutable.</div>
          </div>
        </article>
        """,
        unsafe_allow_html=True,
    )
    if st.button("Start Text Interview", key="showcase_text"):
        st.session_state["interview_mode"] = "Text"
        st.switch_page("pages/3_Mode_Selection.py")
with showcase_video:
    st.markdown(
        """
        <article class="showcase-card">
          <div class="mode-tag">VIDEO INTERVIEW</div>
          <h3>AI interviewer experience</h3>
          <p>Virtual avatar preview for natural, face-to-face interview practice.</p>
          <div class="video-preview"><div class="video-status">● LIVE AVATAR PREVIEW</div><div class="video-person">AI</div></div>
        </article>
        """,
        unsafe_allow_html=True,
    )
    if st.button("Start Video Interview", key="showcase_video"):
        st.session_state["interview_mode"] = "Video"
        st.switch_page("pages/3_Mode_Selection.py")


st.markdown('<div id="about" class="anchor"></div>', unsafe_allow_html=True)
st.markdown(
    """
    <section class="cta-section">
      <h2>Your Next Interview Starts Here.</h2>
      <p>Turn preparation into confidence with personalised AI interview practice.</p>
    </section>
    """,
    unsafe_allow_html=True,
)


st.markdown(
    """
    <footer class="landing-footer">
      <div class="footer-grid">
        <div class="footer-brand">
          <div class="brand-wrap"><div class="brand-mark">AI</div><div class="brand-name">AI Interviewer</div></div>
          <p>Personalised AI interview practice for stronger preparation and clearer feedback.</p>
        </div>
        <div class="footer-col"><h4>Product</h4><a href="#features">Features</a><a href="#how-it-works">How It Works</a></div>
        <div class="footer-col"><h4>Company</h4><a href="#about">About</a><a href="mailto:hello@aiinterviewer.example">Contact</a></div>
        <div class="footer-col"><h4>Product</h4><a href="#home">Home</a><a href="#features">Interview Practice</a></div>
      </div>
      <div class="copyright">© 2026 AI Interviewer. Practice tool for interview preparation.</div>
    </footer>
    """,
    unsafe_allow_html=True,
)
