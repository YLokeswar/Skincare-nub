"""
Skincare Hub: AI-Powered Personalized Skincare
Streamlit Application — Main Entry Point
"""
import streamlit as st
import pickle, os
import pandas as pd
import numpy as np
from recommender import get_routine, get_products, get_ingredients, get_full_recommendation
from chatbot import get_response
from auth import register_user, login_user, init_db

# Initialize the database on startup
init_db()

# ──────────────────────────────────────────────────────────
#  CONFIG & SETUP
# ──────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Skincare Hub · AI Skincare",
    page_icon="🧬",
    layout="wide",
    initial_sidebar_state="expanded",
)

BASE = os.path.dirname(os.path.abspath(__file__))
MODELS = os.path.join(BASE, "saved_models")

@st.cache_resource
def load_models():
    models = {}
    try:
        models["skin_clf"]    = pickle.load(open(os.path.join(MODELS, "skin_type_model.pkl"), "rb"))
        models["skin_scaler"] = pickle.load(open(os.path.join(MODELS, "skin_type_scaler.pkl"), "rb"))
    except FileNotFoundError:
        models["skin_clf"] = models["skin_scaler"] = None
    try:
        models["concern_clf"]    = pickle.load(open(os.path.join(MODELS, "skin_concern_model.pkl"), "rb"))
        models["concern_scaler"] = pickle.load(open(os.path.join(MODELS, "skin_concern_scaler.pkl"), "rb"))
    except FileNotFoundError:
        models["concern_clf"] = models["concern_scaler"] = None
    return models

M = load_models()

# ──────────────────────────────────────────────────────────
#  CUSTOM CSS
# ──────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
:root {
    --accent: #E8A0BF; --accent2: #BA90C6; --accent3: #C0DBEA;
    --bg-card: rgba(255,255,255,0.04); --border: rgba(255,255,255,0.08);
}
html, body, [class*="st-"] { font-family: 'Inter', sans-serif; }

/* Hero gradient */
.hero { background: linear-gradient(135deg, #1a1a2e 0%, #16213e 50%, #0f3460 100%);
    border-radius: 20px; padding: 2.5rem; margin-bottom: 1.5rem;
    border: 1px solid var(--border); }
.hero h1 { background: linear-gradient(90deg, #E8A0BF, #BA90C6, #C0DBEA);
    -webkit-background-clip: text; -webkit-text-fill-color: transparent;
    font-size: 2.4rem; font-weight: 700; margin: 0; }
.hero p { color: #a0aec0; font-size: 1.05rem; margin-top: .5rem; }

/* Glass card */
.glass { background: var(--bg-card); border: 1px solid var(--border);
    border-radius: 16px; padding: 1.5rem; margin-bottom: 1rem;
    backdrop-filter: blur(12px); transition: transform .2s, box-shadow .2s; }
.glass:hover { transform: translateY(-2px); box-shadow: 0 8px 32px rgba(232,160,191,.12); }
.glass h3 { color: #E8A0BF; margin-top: 0; font-size: 1.15rem; }
.glass p, .glass li { color: #cbd5e0; }

/* Metric badge */
.metric-badge { display:inline-block; padding: .45rem 1.2rem; border-radius: 99px;
    font-weight: 600; font-size: .95rem; margin: .25rem; }
.badge-pink   { background: rgba(232,160,191,.18); color: #E8A0BF; border: 1px solid rgba(232,160,191,.3); }
.badge-purple { background: rgba(186,144,198,.18); color: #BA90C6; border: 1px solid rgba(186,144,198,.3); }
.badge-blue   { background: rgba(192,219,234,.18); color: #C0DBEA; border: 1px solid rgba(192,219,234,.3); }

/* Product card */
.prod-card { background: linear-gradient(145deg, rgba(232,160,191,.06), rgba(186,144,198,.06));
    border: 1px solid var(--border); border-radius: 14px; padding: 1.2rem; margin-bottom: .8rem; }
.prod-card h4 { color: #E8A0BF; margin: 0 0 .3rem 0; font-size: 1rem; }
.prod-card .tag { display: inline-block; background: rgba(186,144,198,.15);
    color: #BA90C6; padding: 2px 10px; border-radius: 99px; font-size: .78rem; margin-right: .4rem; }

/* Sidebar */
section[data-testid="stSidebar"] { background: linear-gradient(180deg, #1a1a2e, #16213e); }
section[data-testid="stSidebar"] .stRadio label { color: #cbd5e0 !important; }

/* Chat */
.chat-user { background: rgba(232,160,191,.1); border-left: 3px solid #E8A0BF;
    padding: .8rem 1rem; border-radius: 0 12px 12px 0; margin: .5rem 0; color: #e2e8f0; }
.chat-bot  { background: rgba(186,144,198,.08); border-left: 3px solid #BA90C6;
    padding: .8rem 1rem; border-radius: 0 12px 12px 0; margin: .5rem 0; color: #e2e8f0; }

/* Buttons */
.stButton > button { background: linear-gradient(135deg, #E8A0BF, #BA90C6) !important;
    color: #1a1a2e !important; border: none !important; border-radius: 12px !important;
    padding: .6rem 2rem !important; font-weight: 600 !important;
    transition: all .3s !important; }
.stButton > button:hover { transform: scale(1.03); box-shadow: 0 6px 24px rgba(232,160,191,.35) !important; }

/* Slider */
.stSlider > div > div > div { background: linear-gradient(90deg, #E8A0BF, #BA90C6) !important; }

/* Auth card */
.auth-card { background: linear-gradient(145deg, rgba(26,26,46,.95), rgba(22,33,62,.95));
    border: 1px solid rgba(232,160,191,.2); border-radius: 20px; padding: 2.5rem;
    max-width: 480px; margin: 0 auto; backdrop-filter: blur(16px);
    box-shadow: 0 16px 48px rgba(0,0,0,.4); }
.auth-card h2 { background: linear-gradient(90deg, #E8A0BF, #BA90C6, #C0DBEA);
    -webkit-background-clip: text; -webkit-text-fill-color: transparent;
    font-size: 1.6rem; text-align: center; margin-bottom: .3rem; }
.auth-card .auth-sub { color: #a0aec0; text-align: center; font-size: .92rem;
    margin-bottom: 1.5rem; }
.auth-divider { display: flex; align-items: center; margin: 1.2rem 0; }
.auth-divider::before, .auth-divider::after { content: ''; flex: 1; height: 1px;
    background: rgba(255,255,255,.08); }
.auth-divider span { color: #718096; font-size: .82rem; padding: 0 .8rem; }
.user-welcome { background: linear-gradient(135deg, rgba(232,160,191,.08), rgba(186,144,198,.08));
    border: 1px solid rgba(232,160,191,.15); border-radius: 16px;
    padding: 1.2rem 1.8rem; text-align: center; margin-bottom: 1.5rem; }
.user-welcome h3 { color: #E8A0BF; margin: 0; font-size: 1.3rem; }
.user-welcome p { color: #a0aec0; margin: .3rem 0 0 0; font-size: .9rem; }
.user-id-badge { display: inline-block; background: rgba(186,144,198,.15);
    color: #BA90C6; padding: 4px 14px; border-radius: 99px; font-size: .78rem;
    font-family: monospace; margin-top: .5rem; border: 1px solid rgba(186,144,198,.25); }
</style>
""", unsafe_allow_html=True)

# ──────────────────────────────────────────────────────────
#  SIDEBAR NAVIGATION
# ──────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## 🧬 Skincare Hub")
    st.caption("AI-Powered Personalized Skincare")
    st.divider()

    # Show user info + logout if logged in
    if st.session_state.get("logged_in"):
        user = st.session_state["user"]
        st.markdown(f"👤 **{user['name']}**")
        st.caption(f"📧 {user['email']}  ·  🎂 Age {user['age']}")
        st.caption(f"🆔 `{user['user_id']}`")
        if st.button("🚪 Logout", use_container_width=True, key="logout_btn"):
            for k in ["logged_in", "user"]:
                st.session_state.pop(k, None)
            st.rerun()
        st.divider()

    page = st.radio(
        "Navigate",
        ["🏠 Home", "🧬 Complete Analysis", "🔬 Skin Analyzer", "🎯 Concern Detector",
         "📋 Routine Builder", "🛍️ Product Finder", "💬 Chatbot"],
        label_visibility="collapsed",
    )
    st.divider()
    st.caption("Built with scikit-learn & Streamlit")

# ══════════════════════════════════════════════════════════
#  🏠 HOME
# ══════════════════════════════════════════════════════════
if page == "🏠 Home":
    st.markdown("""
    <div class="hero">
        <h1>🧬 Skincare Hub</h1>
        <p>AI-powered personalized skincare analysis, routines & product recommendations.<br>
        Powered by SVM & Logistic Regression machine learning models.</p>
    </div>
    """, unsafe_allow_html=True)

    # ── AUTH GATE: Login / Register ────────────────────────
    if not st.session_state.get("logged_in"):
        st.markdown('<div class="auth-card"><h2>Welcome Back 👋</h2><p class="auth-sub">Sign in to access your personalized skincare dashboard</p></div>', unsafe_allow_html=True)

        auth_tab_login, auth_tab_register = st.tabs(["🔑 Login", "✨ Create Account"])

        # ── LOGIN TAB ──────────────────────────────────────
        with auth_tab_login:
            with st.form("login_form"):
                login_email = st.text_input("📧 Email", placeholder="you@example.com", key="login_email")
                login_pw    = st.text_input("🔒 Password", type="password", placeholder="Enter your password", key="login_pw")
                login_submit = st.form_submit_button("🔑 Sign In", use_container_width=True)

            if login_submit:
                if not login_email or not login_pw:
                    st.error("Please fill in both email and password.")
                else:
                    result = login_user(login_email.strip(), login_pw)
                    if result["success"]:
                        st.session_state["logged_in"] = True
                        st.session_state["user"] = result["user"]
                        st.rerun()
                    else:
                        st.error(f"❌ {result['message']}")

        # ── REGISTER TAB ───────────────────────────────────
        with auth_tab_register:
            with st.form("register_form"):
                reg_name  = st.text_input("👤 Full Name", placeholder="John Doe", key="reg_name")
                reg_email = st.text_input("📧 Email", placeholder="you@example.com", key="reg_email")
                reg_pw    = st.text_input("🔒 Password", type="password", placeholder="Min 6 characters", key="reg_pw")
                reg_pw2   = st.text_input("🔒 Confirm Password", type="password", placeholder="Re-enter password", key="reg_pw2")
                reg_age   = st.number_input("🎂 Age", min_value=13, max_value=120, value=25, step=1, key="reg_age")
                reg_submit = st.form_submit_button("✨ Create Account", use_container_width=True)

            if reg_submit:
                if not reg_name or not reg_email or not reg_pw:
                    st.error("Please fill in all fields.")
                elif len(reg_pw) < 6:
                    st.error("Password must be at least 6 characters.")
                elif reg_pw != reg_pw2:
                    st.error("Passwords do not match.")
                else:
                    result = register_user(reg_name.strip(), reg_email.strip(), reg_pw, reg_age)
                    if result["success"]:
                        st.session_state["logged_in"] = True
                        st.session_state["user"] = result["user"]
                        st.balloons()
                        st.rerun()
                    else:
                        st.error(f"❌ {result['message']}")

    else:
        # ── LOGGED-IN HOME ────────────────────────────────
        user = st.session_state["user"]
        st.markdown(f"""
        <div class="user-welcome">
            <h3>Welcome back, {user["name"]}! 🌟</h3>
            <p>Your personalized skincare dashboard is ready</p>
            <span class="user-id-badge">🆔 {user["user_id"]}</span>
        </div>
        """, unsafe_allow_html=True)

        c1, c2, c3 = st.columns(3)
        with c1:
            st.markdown("""<div class="glass">
                <h3>🔬 Skin Analyzer</h3>
                <p>SVM model predicts your skin type from 7 self-assessed features on a 1-10 scale.</p>
            </div>""", unsafe_allow_html=True)
        with c2:
            st.markdown("""<div class="glass">
                <h3>🎯 Concern Detector</h3>
                <p>Logistic Regression identifies your primary skin concern from 5 key indicators.</p>
            </div>""", unsafe_allow_html=True)
        with c3:
            st.markdown("""<div class="glass">
                <h3>💡 Smart Routines</h3>
                <p>Get AM/PM routines, product picks, and ingredient guides tailored to your results.</p>
            </div>""", unsafe_allow_html=True)

        st.markdown("---")
        m1, m2, m3, m4 = st.columns(4)
        m1.metric("Skin Types", "5", help="Normal · Oily · Dry · Combination · Sensitive")
        m2.metric("Concerns", "5", help="Acne · Pigmentation · Dryness · Aging · Redness")
        m3.metric("Products", "25+", help="Curated recommendations per concern")
        m4.metric("ML Models", "2", help="SVM + Logistic Regression")

        if M["skin_clf"] is None:
            st.warning("⚠️ Models not found. Run `python skin_model.py` to train and save models.")

# ══════════════════════════════════════════════════════════
#  🧬 COMPLETE ANALYSIS  (One input → All results)
# ══════════════════════════════════════════════════════════
elif page == "🧬 Complete Analysis":
    st.markdown('<div class="hero"><h1>🧬 Complete Skin Analysis</h1><p>Answer once · Get your skin type, concern, routine & products all at once</p></div>', unsafe_allow_html=True)

    st.markdown("#### Rate each on a scale of 1 (low) to 10 (high)")

    # ── Collect all 10 unique inputs ──────────────────────
    col_a, col_b = st.columns(2)
    with col_a:
        st.markdown("##### Skin Characteristics")
        ca_oil   = st.slider("💧 Oiliness — How oily does your skin get?", 1, 10, 5, key="ca_oil")
        ca_sen   = st.slider("⚡ Sensitivity — How easily does your skin react?", 1, 10, 3, key="ca_sen")
        ca_hyd   = st.slider("💦 Hydration — How hydrated does your skin feel?", 1, 10, 6, key="ca_hyd")
        ca_brk   = st.slider("🔴 Breakout Frequency — How often do you break out?", 1, 10, 3, key="ca_brk")
        ca_red   = st.slider("🌡️ Redness — Do you experience facial redness?", 1, 10, 3, key="ca_red")
    with col_b:
        st.markdown("##### Concern Indicators")
        ca_pig   = st.slider("🎨 Pigmentation / Dark Spots", 1, 10, 3, key="ca_pig")
        ca_tex   = st.slider("✋ Texture — How rough / uneven is your skin?", 1, 10, 3, key="ca_tex")
        ca_acne  = st.slider("🩹 Acne Severity", 1, 10, 3, key="ca_acne")
        ca_dark  = st.slider("🌑 Dark Spots Intensity", 1, 10, 3, key="ca_dark")
        ca_fine  = st.slider("〰️ Fine Lines / Wrinkles", 1, 10, 3, key="ca_fine")

    if st.button("🧬 Run Complete Analysis", use_container_width=True):
        # ── 1) SKIN TYPE (SVM) ─────────────────────────
        skin_features = np.array([[ca_oil, ca_sen, ca_hyd, ca_brk, ca_red, ca_pig, ca_tex]])
        if M["skin_clf"] and M["skin_scaler"]:
            skin_pred = M["skin_clf"].predict(M["skin_scaler"].transform(skin_features))[0]
        else:
            if ca_oil >= 7 and ca_brk >= 6: skin_pred = "Oily"
            elif ca_oil <= 3 and ca_hyd <= 4: skin_pred = "Dry"
            elif ca_sen >= 7 and ca_red >= 6: skin_pred = "Sensitive"
            elif 4 <= ca_oil <= 7 and abs(ca_oil - ca_hyd) >= 2: skin_pred = "Combination"
            else: skin_pred = "Normal"

        # ── 2) CONCERN (Logistic Regression) ───────────
        concern_features = np.array([[ca_oil, ca_sen, ca_acne, ca_dark, ca_fine]])
        if M["concern_clf"] and M["concern_scaler"]:
            concern_pred = M["concern_clf"].predict(M["concern_scaler"].transform(concern_features))[0]
        else:
            scores = {"Acne": ca_acne, "Pigmentation": ca_dark, "Dryness": 10 - ca_oil,
                      "Aging": ca_fine, "Redness": ca_sen}
            concern_pred = max(scores, key=scores.get)

        st.session_state["skin_type"] = skin_pred
        st.session_state["concern"] = concern_pred

        # ── RESULTS HEADER ─────────────────────────────
        st.markdown("---")
        r1, r2 = st.columns(2)
        with r1:
            st.markdown(f"""
            <div class="glass" style="text-align:center;">
                <h3>🔬 Skin Type</h3>
                <p style="font-size:2rem;font-weight:700;color:#E8A0BF;margin:0;">{skin_pred}</p>
                <p>Predicted by SVM model</p>
            </div>""", unsafe_allow_html=True)
        with r2:
            st.markdown(f"""
            <div class="glass" style="text-align:center;">
                <h3>🎯 Primary Concern</h3>
                <p style="font-size:2rem;font-weight:700;color:#BA90C6;margin:0;">{concern_pred}</p>
                <p>Predicted by Logistic Regression</p>
            </div>""", unsafe_allow_html=True)

        # ── 3) ROUTINE ─────────────────────────────────
        st.markdown("---")
        st.markdown(f"## 📋 Personalized Routine for **{skin_pred}** Skin")
        routine = get_routine(skin_pred)
        rc1, rc2 = st.columns(2)
        with rc1:
            st.markdown("### ☀️ Morning Routine")
            for i, (name, desc) in enumerate(routine["morning"], 1):
                st.markdown(f"""<div class="glass">
                    <h3>Step {i}: {name}</h3><p>{desc}</p>
                </div>""", unsafe_allow_html=True)
        with rc2:
            st.markdown("### 🌙 Evening Routine")
            for i, (name, desc) in enumerate(routine["evening"], 1):
                st.markdown(f"""<div class="glass">
                    <h3>Step {i}: {name}</h3><p>{desc}</p>
                </div>""", unsafe_allow_html=True)

        # ── 4) PRODUCTS ────────────────────────────────
        st.markdown("---")
        st.markdown(f"## 🛍️ Products for **{concern_pred}**")
        prods = get_products(concern_pred)
        pcols = st.columns(min(len(prods), 3))
        for i, p in enumerate(prods):
            with pcols[i % 3]:
                st.markdown(f"""<div class="prod-card">
                    <h4>⭐ {p['name']}</h4>
                    <span class="tag">{p['type']}</span>
                    <span class="tag">{p['price']}</span>
                    <p style="color:#a0aec0;margin-top:.5rem;font-size:.88rem;">🔑 {p['key']}</p>
                </div>""", unsafe_allow_html=True)

        # ── 5) INGREDIENTS ─────────────────────────────
        st.markdown("---")
        st.markdown(f"## 🧪 Ingredient Guide for **{concern_pred}**")
        ingr = get_ingredients(concern_pred)
        ic1, ic2 = st.columns(2)
        with ic1:
            st.markdown("### ✅ Look For")
            for ing in ingr["look_for"]:
                st.markdown(f"- 🟢 **{ing}**")
        with ic2:
            st.markdown("### ❌ Avoid")
            for ing in ingr["avoid"]:
                st.markdown(f"- 🔴 **{ing}**")

# ══════════════════════════════════════════════════════════
#  🔬 SKIN ANALYZER  (SVM)
# ══════════════════════════════════════════════════════════
elif page == "🔬 Skin Analyzer":
    st.markdown('<div class="hero"><h1>🔬 Skin Type Analyzer</h1><p>Answer 7 quick questions · Powered by SVM</p></div>', unsafe_allow_html=True)

    col_l, col_r = st.columns([2, 1])
    with col_l:
        st.markdown("#### Rate each on a scale of 1 (low) to 10 (high)")
        oiliness   = st.slider("💧 Oiliness — How oily does your skin get?", 1, 10, 5, key="st_oil")
        sensitivity= st.slider("⚡ Sensitivity — How easily does your skin react?", 1, 10, 3, key="st_sen")
        hydration  = st.slider("💦 Hydration — How hydrated does your skin feel?", 1, 10, 6, key="st_hyd")
        breakout   = st.slider("🔴 Breakout Frequency — How often do you break out?", 1, 10, 3, key="st_brk")
        redness    = st.slider("🌡️ Redness — Do you experience facial redness?", 1, 10, 3, key="st_red")
        pigment    = st.slider("🎨 Pigmentation — Uneven skin tone / dark spots?", 1, 10, 3, key="st_pig")
        texture    = st.slider("✋ Texture — How rough / uneven is your skin?", 1, 10, 3, key="st_tex")

    with col_r:
        st.markdown("#### 📊 Your Input Profile")
        labels = ["Oiliness","Sensitivity","Hydration","Breakouts","Redness","Pigmentation","Texture"]
        vals = [oiliness, sensitivity, hydration, breakout, redness, pigment, texture]
        chart_df = pd.DataFrame({"Feature": labels, "Score": vals})
        st.bar_chart(chart_df.set_index("Feature"), color="#E8A0BF")

    if st.button("🔬 Analyze My Skin Type", use_container_width=True):
        features = np.array([[oiliness, sensitivity, hydration, breakout, redness, pigment, texture]])
        if M["skin_clf"] and M["skin_scaler"]:
            scaled = M["skin_scaler"].transform(features)
            pred = M["skin_clf"].predict(scaled)[0]
        else:
            # Rule-based fallback
            if oiliness >= 7 and breakout >= 6: pred = "Oily"
            elif oiliness <= 3 and hydration <= 4: pred = "Dry"
            elif sensitivity >= 7 and redness >= 6: pred = "Sensitive"
            elif 4 <= oiliness <= 7 and abs(oiliness - hydration) >= 2: pred = "Combination"
            else: pred = "Normal"

        st.session_state["skin_type"] = pred
        st.success(f"### ✨ Your Skin Type: **{pred}**")

        # Show quick routine preview
        routine = get_routine(pred)
        c1, c2 = st.columns(2)
        with c1:
            st.markdown("#### ☀️ Morning Routine")
            for emoji_name, desc in routine["morning"]:
                st.markdown(f"**{emoji_name}**  \n{desc}")
        with c2:
            st.markdown("#### 🌙 Evening Routine")
            for emoji_name, desc in routine["evening"]:
                st.markdown(f"**{emoji_name}**  \n{desc}")

# ══════════════════════════════════════════════════════════
#  🎯 CONCERN DETECTOR  (Logistic Regression)
# ══════════════════════════════════════════════════════════
elif page == "🎯 Concern Detector":
    st.markdown('<div class="hero"><h1>🎯 Concern Detector</h1><p>Identify your primary skin concern · Logistic Regression</p></div>', unsafe_allow_html=True)

    col_l, col_r = st.columns([2, 1])
    with col_l:
        st.markdown("#### Rate each on a scale of 1 (low) to 10 (high)")
        c_oil  = st.slider("💧 Oiliness", 1, 10, 5, key="c_oil")
        c_sen  = st.slider("⚡ Sensitivity", 1, 10, 5, key="c_sen")
        c_acne = st.slider("🔴 Acne Severity", 1, 10, 3, key="c_acne")
        c_dark = st.slider("🎨 Dark Spots / Pigmentation", 1, 10, 3, key="c_dark")
        c_fine = st.slider("〰️ Fine Lines / Wrinkles", 1, 10, 3, key="c_fine")

    with col_r:
        st.markdown("#### 📊 Your Concern Profile")
        labels = ["Oiliness","Sensitivity","Acne","Dark Spots","Fine Lines"]
        vals = [c_oil, c_sen, c_acne, c_dark, c_fine]
        chart_df = pd.DataFrame({"Feature": labels, "Score": vals})
        st.bar_chart(chart_df.set_index("Feature"), color="#BA90C6")

    if st.button("🎯 Detect My Concern", use_container_width=True):
        features = np.array([[c_oil, c_sen, c_acne, c_dark, c_fine]])
        if M["concern_clf"] and M["concern_scaler"]:
            scaled = M["concern_scaler"].transform(features)
            pred = M["concern_clf"].predict(scaled)[0]
        else:
            scores = {"Acne": c_acne, "Pigmentation": c_dark, "Dryness": 10-c_oil,
                      "Aging": c_fine, "Redness": c_sen}
            pred = max(scores, key=scores.get)

        st.session_state["concern"] = pred
        st.success(f"### 🎯 Primary Concern: **{pred}**")

        # Products & Ingredients
        prods = get_products(pred)
        ingr  = get_ingredients(pred)

        st.markdown("#### 🛍️ Recommended Products")
        cols = st.columns(min(len(prods), 3))
        for i, p in enumerate(prods):
            with cols[i % 3]:
                st.markdown(f"""<div class="prod-card">
                    <h4>{p['name']}</h4>
                    <span class="tag">{p['type']}</span>
                    <span class="tag">{p['price']}</span>
                    <p style="color:#a0aec0;margin-top:.5rem;font-size:.88rem;">Key: {p['key']}</p>
                </div>""", unsafe_allow_html=True)

        c1, c2 = st.columns(2)
        with c1:
            st.markdown("#### ✅ Ingredients to Look For")
            for ing in ingr["look_for"]:
                st.markdown(f"- 🟢 {ing}")
        with c2:
            st.markdown("#### ❌ Ingredients to Avoid")
            for ing in ingr["avoid"]:
                st.markdown(f"- 🔴 {ing}")

# ══════════════════════════════════════════════════════════
#  📋 ROUTINE BUILDER
# ══════════════════════════════════════════════════════════
elif page == "📋 Routine Builder":
    st.markdown('<div class="hero"><h1>📋 Personalized Routine Builder</h1><p>AM & PM routines customized to your skin type</p></div>', unsafe_allow_html=True)

    skin = st.selectbox("Select your skin type", ["Normal","Oily","Dry","Combination","Sensitive"],
                        index=["Normal","Oily","Dry","Combination","Sensitive"].index(
                            st.session_state.get("skin_type","Normal")))

    routine = get_routine(skin)
    c1, c2 = st.columns(2)
    with c1:
        st.markdown("### ☀️ Morning Routine")
        for i, (name, desc) in enumerate(routine["morning"], 1):
            st.markdown(f"""<div class="glass">
                <h3>Step {i}: {name}</h3><p>{desc}</p>
            </div>""", unsafe_allow_html=True)
    with c2:
        st.markdown("### 🌙 Evening Routine")
        for i, (name, desc) in enumerate(routine["evening"], 1):
            st.markdown(f"""<div class="glass">
                <h3>Step {i}: {name}</h3><p>{desc}</p>
            </div>""", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════
#  🛍️ PRODUCT FINDER
# ══════════════════════════════════════════════════════════
elif page == "🛍️ Product Finder":
    st.markdown('<div class="hero"><h1>🛍️ Product Finder</h1><p>Expert-curated product recommendations for your concern</p></div>', unsafe_allow_html=True)

    concern = st.selectbox("Select your concern",
                           ["Acne","Pigmentation","Dryness","Aging","Redness"],
                           index=["Acne","Pigmentation","Dryness","Aging","Redness"].index(
                               st.session_state.get("concern","Acne")))

    prods = get_products(concern)
    ingr  = get_ingredients(concern)

    st.markdown(f"### 🛍️ Top Products for **{concern}**")
    for p in prods:
        st.markdown(f"""<div class="prod-card">
            <h4>⭐ {p['name']}</h4>
            <span class="tag">{p['type']}</span>
            <span class="tag">{p['price']}</span>
            <p style="color:#a0aec0;margin-top:.5rem;font-size:.88rem;">🔑 Key ingredient: {p['key']}</p>
        </div>""", unsafe_allow_html=True)

    st.markdown("---")
    c1, c2 = st.columns(2)
    with c1:
        st.markdown("### ✅ Look For These Ingredients")
        for ing in ingr["look_for"]:
            st.markdown(f"- 🟢 **{ing}**")
    with c2:
        st.markdown("### ❌ Avoid These Ingredients")
        for ing in ingr["avoid"]:
            st.markdown(f"- 🔴 **{ing}**")

# ══════════════════════════════════════════════════════════
#  💬 CHATBOT
# ══════════════════════════════════════════════════════════
elif page == "💬 Chatbot":
    st.markdown('<div class="hero"><h1>💬 Skincare Chatbot</h1><p>Ask me anything about skincare · No API key needed</p></div>', unsafe_allow_html=True)

    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []

    # Display chat history
    for msg in st.session_state.chat_history:
        if msg["role"] == "user":
            st.markdown(f'<div class="chat-user">🧑 <strong>You:</strong> {msg["text"]}</div>', unsafe_allow_html=True)
        else:
            st.markdown(f'<div class="chat-bot">🤖 <strong>SkinBot:</strong> {msg["text"]}</div>', unsafe_allow_html=True)

    # Input
    with st.form("chat_form", clear_on_submit=True):
        user_input = st.text_input("Ask about skincare...", placeholder="e.g. What's good for acne?", label_visibility="collapsed")
        submitted = st.form_submit_button("Send 💬", use_container_width=True)

    if submitted and user_input:
        reply = get_response(user_input)
        st.session_state.chat_history.append({"role": "user", "text": user_input})
        st.session_state.chat_history.append({"role": "bot",  "text": reply})
        st.rerun()

    # Quick suggestions
    st.markdown("---")
    st.markdown("#### 💡 Try asking about:")
    suggestions = ["What's my routine?", "Tell me about retinol", "Help with acne",
                   "Best sunscreen tips", "Vitamin C benefits", "How to reduce redness"]
    cols = st.columns(3)
    for i, s in enumerate(suggestions):
        with cols[i % 3]:
            st.markdown(f'<span class="metric-badge badge-purple">{s}</span>', unsafe_allow_html=True)
