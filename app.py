import os
from pathlib import Path

import numpy as np
import pandas as pd
import streamlit as st
from PIL import Image
import joblib
import tensorflow as tf

from tensorflow.keras.applications import EfficientNetB3
from tensorflow.keras.layers import Input, Dense, Dropout, GlobalAveragePooling2D
from tensorflow.keras.models import Model
from tensorflow.keras.applications.efficientnet import preprocess_input


# =============================================================================
# STREAMLIT CONFIG
# =============================================================================
st.set_page_config(
    page_title="Akciğer Kanseri Asistanı",
    page_icon="",
    layout="wide",
)


# =============================================================================
# ULTRA PREMIUM UI (CSS) - Yapıyı bozmadan sadece stil iyileştirme
# =============================================================================
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap');
    @import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;600;700&display=swap');

    :root{
        --bg1:#070B14;
        --bg2:#0B1425;
        --bg3:#071C2B;
        --glass:rgba(255,255,255,0.07);
        --glass2:rgba(255,255,255,0.04);
        --stroke:rgba(255,255,255,0.12);
        --stroke2:rgba(255,255,255,0.08);
        --text:#eaf2ff;
        --muted:rgba(234,242,255,0.75);
        --muted2:rgba(234,242,255,0.55);
        --brand1:#00C6FF;
        --brand2:#7C3AED;
        --brand3:#3A7BD5;
        --ok:#4ade80;
        --warn:#fbbf24;
        --danger:#fb7185;
        --shadow: 0 30px 90px rgba(0,0,0,0.45);
        --shadow2: 0 18px 40px rgba(0,0,0,0.35);
        --radius: 22px;
    }

    * { font-family: 'Inter', sans-serif; }
    html, body, [class*="css"] { color: var(--text); }

    .main{
        background:
          radial-gradient(1200px 600px at 12% 10%, rgba(124,58,237,0.35), transparent 60%),
          radial-gradient(900px 500px at 85% 25%, rgba(0,198,255,0.25), transparent 60%),
          radial-gradient(900px 500px at 65% 85%, rgba(58,123,213,0.18), transparent 60%),
          linear-gradient(180deg, var(--bg1) 0%, var(--bg2) 45%, var(--bg3) 100%);
    }

    /* Sidebar */
    section[data-testid="stSidebar"]{
        background:
          radial-gradient(800px 500px at 20% 10%, rgba(124,58,237,0.25), transparent 55%),
          linear-gradient(180deg, rgba(10,16,32,0.98) 0%, rgba(12,24,40,0.98) 100%);
        border-right: 1px solid rgba(255,255,255,0.08);
    }
    section[data-testid="stSidebar"] .stMarkdown, 
    section[data-testid="stSidebar"] label,
    section[data-testid="stSidebar"] p{
        color: rgba(234,242,255,0.82) !important;
    }

    .block-container{
        padding-top: 1.6rem;
        padding-bottom: 2rem;
        max-width: 1200px;
    }

    /* Top hero glow separator */
    .hero-wrap{
        position: relative;
        padding: 22px 24px;
        border-radius: var(--radius);
        background:
          linear-gradient(180deg, rgba(255,255,255,0.08), rgba(255,255,255,0.03));
        border: 1px solid rgba(255,255,255,0.12);
        box-shadow: var(--shadow);
        overflow: hidden;
        margin-bottom: 1.1rem;
    }
    .hero-wrap:before{
        content:"";
        position:absolute;
        inset:-2px;
        background: radial-gradient(900px 220px at 20% 0%, rgba(0,198,255,0.35), transparent 60%),
                    radial-gradient(900px 220px at 80% 0%, rgba(124,58,237,0.30), transparent 60%);
        filter: blur(18px);
        opacity:0.9;
        pointer-events:none;
    }
    .hero-inner{
        position:relative;
        z-index:2;
    }

    h1, h2, h3{
        color: var(--text) !important;
        letter-spacing: -0.4px;
    }
    h1{
        font-family: "Space Grotesk", sans-serif !important;
        font-weight: 700 !important;
        font-size: 2.0rem !important;
        margin-bottom: 0.25rem !important;
    }

    .subtle{
        opacity: 0.85;
        font-size: 0.95rem;
        color: var(--muted);
        line-height: 1.45;
    }

    /* Premium card */
    .card{
        background:
          linear-gradient(180deg, rgba(255,255,255,0.08), rgba(255,255,255,0.02));
        border: 1px solid rgba(255,255,255,0.12);
        border-radius: var(--radius);
        padding: 22px 24px;
        box-shadow: var(--shadow2);
        backdrop-filter: blur(14px);
        margin-bottom: 1rem;
        position: relative;
        overflow: hidden;
    }
    .card:after{
        content:"";
        position:absolute;
        width: 360px;
        height: 360px;
        right: -220px;
        top: -240px;
        background: radial-gradient(circle at 30% 30%, rgba(0,198,255,0.20), transparent 55%),
                    radial-gradient(circle at 70% 70%, rgba(124,58,237,0.18), transparent 55%);
        filter: blur(2px);
        opacity: 0.85;
        pointer-events:none;
    }
    .card-title{
        font-family: "Space Grotesk", sans-serif;
        font-size: 1.05rem;
        font-weight: 700;
        margin-bottom: 0.55rem;
    }

    /* Tab styling */
    [data-baseweb="tab-list"]{
        gap: 10px;
        background: rgba(255,255,255,0.04);
        border: 1px solid rgba(255,255,255,0.10);
        border-radius: 16px;
        padding: 8px;
        margin-bottom: 14px;
        backdrop-filter: blur(12px);
    }
    [data-baseweb="tab"]{
        border-radius: 14px !important;
        padding: 10px 14px !important;
        font-weight: 700 !important;
        color: rgba(234,242,255,0.80) !important;
        background: rgba(255,255,255,0.03) !important;
        border: 1px solid rgba(255,255,255,0.08) !important;
    }
    [data-baseweb="tab"][aria-selected="true"]{
        color: #ffffff !important;
        background: linear-gradient(120deg, rgba(0,198,255,0.30), rgba(124,58,237,0.28)) !important;
        border: 1px solid rgba(255,255,255,0.18) !important;
        box-shadow: 0 14px 36px rgba(0,198,255,0.16);
    }

    /* Inputs */
    .stTextInput input, .stNumberInput input, .stSelectbox > div, .stSlider{
        color: var(--text) !important;
    }
    .stSelectbox [data-baseweb="select"]{
        background: rgba(255,255,255,0.05) !important;
        border: 1px solid rgba(255,255,255,0.10) !important;
        border-radius: 14px !important;
    }
    .stTextInput input, .stNumberInput input{
        background: rgba(255,255,255,0.05) !important;
        border: 1px solid rgba(255,255,255,0.10) !important;
        border-radius: 14px !important;
    }
    .stSlider [data-baseweb="slider"]{
        background: transparent !important;
    }

    /* Buttons */
    .stButton>button{
        border-radius: 14px;
        background: linear-gradient(120deg, var(--brand3), var(--brand1), var(--brand2));
        color: #ffffff;
        font-weight: 800;
        letter-spacing: 0.2px;
        padding: 0.75rem 1.6rem;
        border: 1px solid rgba(255,255,255,0.16);
        box-shadow: 0 14px 40px rgba(0,198,255,0.22);
        transition: transform 0.12s ease, filter 0.12s ease;
    }
    .stButton>button:hover{
        transform: translateY(-1px);
        filter: brightness(1.07);
    }

    /* Metrics */
    .metric{
        background: rgba(255,255,255,0.05);
        border: 1px solid rgba(255,255,255,0.12);
        border-radius: 18px;
        padding: 16px 16px;
        text-align: center;
        box-shadow: 0 16px 40px rgba(0,0,0,0.25);
        backdrop-filter: blur(12px);
    }
    .metric-value{
        font-family: "Space Grotesk", sans-serif;
        font-size: 1.75rem;
        font-weight: 800;
        margin-bottom: 4px;
    }
    .metric-label{
        font-size: 0.82rem;
        color: var(--muted2);
        font-weight: 600;
        letter-spacing: 0.2px;
    }

    /* Badges */
    .badge-ok, .badge-warn, .badge-danger{
        display: inline-flex;
        align-items: center;
        gap: 8px;
        padding: 8px 14px;
        border-radius: 999px;
        font-weight: 800;
        border: 1px solid rgba(255,255,255,0.16);
        box-shadow: 0 14px 30px rgba(0,0,0,0.25);
    }
    .badge-ok{ background: rgba(74,222,128,0.13); color: var(--ok); }
    .badge-warn{ background: rgba(251,191,36,0.14); color: var(--warn); }
    .badge-danger{ background: rgba(251,113,133,0.14); color: var(--danger); }

    .divider{
        height: 1px;
        background: rgba(255,255,255,0.10);
        margin: 14px 0;
    }

    .hint{
        padding: 12px 14px;
        border-radius: 16px;
        background: rgba(255,255,255,0.04);
        border: 1px solid rgba(255,255,255,0.10);
        color: rgba(234,242,255,0.78);
        font-size: 0.92rem;
    }

    /* Progress bar */
    .stProgress > div > div > div{
        background: linear-gradient(90deg, rgba(0,198,255,0.95), rgba(124,58,237,0.95)) !important;
    }

    /* Image styling */
    img{
        border-radius: 18px;
        border: 1px solid rgba(255,255,255,0.10);
        box-shadow: 0 16px 50px rgba(0,0,0,0.35);
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# =============================================================================
# CONSTANTS
# =============================================================================
IMAGE_MODEL_PATH = Path("best_model.h5")
META_MODEL_PATH = Path("metadata_rf.joblib")
IMG_SIZE = (300, 300)
NUM_CLASSES = 2


# =============================================================================
# IMAGE MODEL LOADER (LEGACY SAFE)
# =============================================================================
@st.cache_resource(show_spinner="CNN modeli yükleniyor...")
def load_image_model(path: Path):
    if not path.exists():
        return None

    base = EfficientNetB3(
        weights="imagenet",
        include_top=False,
        input_shape=IMG_SIZE + (3,)
    )

    for layer in base.layers[:-60]:
        layer.trainable = False
    for layer in base.layers[-60:]:
        layer.trainable = True

    inputs = Input(shape=IMG_SIZE + (3,))
    x = base(inputs)
    x = GlobalAveragePooling2D()(x)
    x = Dense(256, activation="relu")(x)
    x = Dropout(0.3)(x)
    outputs = Dense(NUM_CLASSES, activation="softmax")(x)

    model = Model(inputs, outputs)
    model.load_weights(path)

    return model


# =============================================================================
# METADATA MODEL LOADER
# =============================================================================
@st.cache_resource(show_spinner="Metadata modeli yükleniyor...")
def load_meta_model(path: Path):
    if not path.exists():
        return None
    return joblib.load(path)


# =============================================================================
# IMAGE PREDICTION
# =============================================================================
def predict_from_image(model, uploaded_file):
    image = Image.open(uploaded_file).convert("RGB")
    preview = image.copy()

    image = image.resize(IMG_SIZE)
    arr = np.array(image)
    arr = preprocess_input(arr)
    arr = np.expand_dims(arr, axis=0)

    preds = model.predict(arr)[0]
    prob_cancer = float(preds[0])
    prob_normal = float(preds[1])

    label = "Cancer" if prob_cancer >= prob_normal else "Normal"
    return label, prob_cancer, prob_normal, preview


# =============================================================================
# METADATA PREDICTION
# =============================================================================
FEATURE_ORDER = [
    "Yuksek_Tansiyon", "Yuksek_Kolesterol", "VKI", "Sigara",
    "Inme", "Diyabet", "Fiziksel_Aktivite", "Genel_Saglik",
    "Yas", "Cinsiyet"
]


def _risk_label_and_badge(risk: float):
    if risk < 0.30:
        return "Düşük Risk", "badge-ok"
    if risk < 0.60:
        return "Orta Risk", "badge-warn"
    return "Yüksek Risk", "badge-danger"


def predict_from_meta(model, form_data):
    df = pd.DataFrame([form_data])[FEATURE_ORDER]
    proba = model.predict_proba(df)[0]

    raw_risk = float(proba[1])

    adjustment = 0.0
    reasons = []

    if form_data["Sigara"] == 1:
        adjustment += 0.12
        reasons.append("Sigara kullanımı")

    if form_data["Yas"] >= 60:
        adjustment += 0.10
        reasons.append("İleri yaş")
    elif form_data["Yas"] >= 45:
        adjustment += 0.05
        reasons.append("Orta-ileri yaş")

    if form_data["Fiziksel_Aktivite"] == 0:
        adjustment += 0.05
        reasons.append("Düşük fiziksel aktivite")

    if form_data["Genel_Saglik"] <= 2:
        adjustment += 0.05
        reasons.append("Genel sağlık durumu düşük")

    if form_data["Diyabet"] == 1 and form_data["Yuksek_Tansiyon"] == 1:
        adjustment += 0.04
        reasons.append("Diyabet + tansiyon birlikteliği")

    calibrated_risk = min(max(raw_risk + adjustment, 0.0), 0.99)
    label, badge = _risk_label_and_badge(calibrated_risk)

    return {
        "label": label,
        "badge": badge,
        "risk": calibrated_risk,
        "raw_risk": raw_risk,
        "reasons": reasons
    }


# =============================================================================
# UI COMPONENTS
# =============================================================================
def hero():
    left, right = st.columns([1.6, 1])

    with left:
        st.markdown('<div class="hero-wrap"><div class="hero-inner">', unsafe_allow_html=True)
        st.markdown(
            """
            <div style="display:flex; align-items:center; gap:12px;">
                <div style="font-size:1.65rem;">🩺</div>
                <div>
                    <div style="font-family:'Space Grotesk',sans-serif; font-size:2.0rem; font-weight:800; line-height:1.05;">
                        Akciğer Kanseri Asistanı
                    </div>
                    <div class="subtle" style="margin-top:6px;">
                        Yapay zeka destekli klinik karar destek sistemi. Röntgen görüntüsü ve hasta bilgileriyle
                        <b>risk değerlendirmesi</b> üretir.
                    </div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.markdown(
            """
            <div class="divider"></div>
            <div class="hint">
                <b>Not:</b> Bu uygulama bir karar destek aracıdır. Nihai klinik değerlendirme hekim tarafından yapılmalıdır.
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.markdown('</div></div>', unsafe_allow_html=True)

    with right:
        st.markdown(
            """
            <div class="card">
                <div class="card-title">Model Paneli</div>
                <div class="subtle">Görüntü Modeli: <b>EfficientNetB3</b></div>
                <div class="subtle">Metadata Modeli: <b>RandomForest</b></div>
                <div class="divider"></div>
                <div class="subtle">Girdi: <b>300×300 RGB</b> • Çıkış: <b>2 sınıf</b></div>
            </div>
            """,
            unsafe_allow_html=True,
        )


def sidebar_models():
    st.sidebar.header("Model Yönetimi")
    st.sidebar.caption("Varsayılan dosyalar: best_model.h5 ve metadata_rf.joblib")

    uploaded_cnn = st.sidebar.file_uploader("CNN Model (.h5)", type=["h5"])
    uploaded_meta = st.sidebar.file_uploader("Metadata Model (.joblib)", type=["joblib"])

    st.sidebar.markdown("---")
    st.sidebar.markdown("**Çalışma Modu**")
    meta_sensitivity = st.sidebar.slider(
        "Metadata Hassasiyet",
        0.0, 1.0, 0.5, 0.05,
        help="0.0: daha konservatif | 1.0: daha hassas (risk artar)."
    )

    cnn_path = IMAGE_MODEL_PATH
    meta_path = META_MODEL_PATH

    if uploaded_cnn:
        with open("uploaded_cnn.h5", "wb") as f:
            f.write(uploaded_cnn.getvalue())
        cnn_path = Path("uploaded_cnn.h5")

    if uploaded_meta:
        with open("uploaded_meta.joblib", "wb") as f:
            f.write(uploaded_meta.getvalue())
        meta_path = Path("uploaded_meta.joblib")

    # meta_sensitivity değerini state'te tutup meta_tab içinde kullanacağız (yapıyı bozmadan)
    st.session_state["meta_sensitivity"] = meta_sensitivity

    return load_image_model(cnn_path), load_meta_model(meta_path)


# =============================================================================
# TABS
# =============================================================================
def image_tab(model):
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("Röntgen Tabanlı Tahmin")
    st.caption("Görüntü yükleyin; model Cancer / Normal olasılıklarını döndürür.")

    uploaded = st.file_uploader("Akciğer röntgeni yükleyin", type=["jpg", "png", "jpeg"])

    if not model:
        st.warning("CNN modeli yüklenemedi. best_model.h5 dosyasını aynı klasöre koyun veya kenar çubuğundan yükleyin.")
        st.markdown("</div>", unsafe_allow_html=True)
        return

    if uploaded:
        label, pc, pn, preview = predict_from_image(model, uploaded)

        cols_top = st.columns([1.2, 1.0])
        with cols_top[0]:
            st.image(preview, caption="Önizleme", use_column_width=True)
        with cols_top[1]:
            st.markdown("<div class='card-title'>Sonuç Özeti</div>", unsafe_allow_html=True)
            badge = "badge-danger" if label == "Cancer" else "badge-ok"
            st.markdown(f"<div class='{badge}'>{label}</div>", unsafe_allow_html=True)
            st.markdown("<div class='divider'></div>", unsafe_allow_html=True)

            mcols = st.columns(2)
            mcols[0].markdown(
                f"<div class='metric'><div class='metric-value'>{pc*100:.1f}%</div><div class='metric-label'>Cancer</div></div>",
                unsafe_allow_html=True,
            )
            mcols[1].markdown(
                f"<div class='metric'><div class='metric-value'>{pn*100:.1f}%</div><div class='metric-label'>Normal</div></div>",
                unsafe_allow_html=True,
            )

            st.markdown("<div class='divider'></div>", unsafe_allow_html=True)
            st.caption("Olasılıklar, modelin softmax çıktılarıdır.")

    st.markdown("</div>", unsafe_allow_html=True)


def meta_tab(model):
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader(" Metadata Tabanlı Risk Analizi")
    st.caption("RandomForest olasılığı + klinik yorum (kalibrasyon) ile 3 seviyeli risk üretir.")

    if not model:
        st.warning("Metadata modeli yüklenemedi. metadata_rf.joblib dosyasını aynı klasöre koyun veya kenar çubuğundan yükleyin.")
        st.markdown("</div>", unsafe_allow_html=True)
        return

    c1, c2 = st.columns(2)

    with c1:
        high_bp = st.selectbox("Yüksek Tansiyon", ["Yok", "Var"])
        high_chol = st.selectbox("Yüksek Kolesterol", ["Yok", "Var"])
        bmi = st.slider("Vücut Kitle İndeksi", 12.0, 60.0, 27.5)
        smoker = st.selectbox("Sigara", ["Hayır", "Evet"])
        age = st.slider("Yaş", 18, 90, 45)

    with c2:
        stroke = st.selectbox("Geçirilmiş İnme", ["Hayır", "Evet"])
        diabetes = st.selectbox("Diyabet", ["Hayır", "Evet"])
        activity = st.selectbox("Fiziksel Aktivite", ["Yetersiz", "Yeterli"])
        general_health = st.slider("Genel Sağlık (1-5)", 1, 5, 3)
        sex = st.selectbox("Cinsiyet", ["Kadın", "Erkek"])

    # Sidebar'dan gelen hassasiyet ayarı (yapıyı bozmadan)
    sensitivity = float(st.session_state.get("meta_sensitivity", 0.5))
    # hassasiyet: 0..1 -> ayarlamayı küçük bir katsayıyla uygula
    # 0.5 nötr, 1.0 daha hassas (risk artar), 0.0 daha konservatif (risk azalır)
    sensitivity_shift = (sensitivity - 0.5) * 0.10  # +-0.05 oynatır

    if st.button("Risk Analizi Yap") and model:
        data = {
            "Yuksek_Tansiyon": 1 if high_bp == "Var" else 0,
            "Yuksek_Kolesterol": 1 if high_chol == "Var" else 0,
            "VKI": float(bmi),
            "Sigara": 1 if smoker == "Evet" else 0,
            "Inme": 1 if stroke == "Evet" else 0,
            "Diyabet": 1 if diabetes == "Evet" else 0,
            "Fiziksel_Aktivite": 1 if activity == "Yeterli" else 0,
            "Genel_Saglik": int(general_health),
            "Yas": int(age),
            "Cinsiyet": 1 if sex == "Erkek" else 0,
        }

        result = predict_from_meta(model, data)

        # Hassasiyet ayarı uygulaması (etiket bozulmadan, sadece risk sunumunu ayarlar)
        risk_adj = min(max(result["risk"] + sensitivity_shift, 0.0), 0.99)
        label, badge = _risk_label_and_badge(risk_adj)

        st.markdown("<div class='card-title'>Sonuç Özeti</div>", unsafe_allow_html=True)
        st.markdown(f"<div class='{badge}'>{label}</div>", unsafe_allow_html=True)

        st.markdown("<div class='divider'></div>", unsafe_allow_html=True)

        cols = st.columns(3)
        cols[0].markdown(
            f"<div class='metric'><div class='metric-value'>{risk_adj*100:.1f}%</div><div class='metric-label'>Kalibre Risk</div></div>",
            unsafe_allow_html=True,
        )
        cols[1].markdown(
            f"<div class='metric'><div class='metric-value'>{result['raw_risk']*100:.1f}%</div><div class='metric-label'>Model Ham</div></div>",
            unsafe_allow_html=True,
        )
        cols[2].markdown(
            f"<div class='metric'><div class='metric-value'>{int(sensitivity*100)}%</div><div class='metric-label'>Hassasiyet</div></div>",
            unsafe_allow_html=True,
        )

        st.markdown("<div class='divider'></div>", unsafe_allow_html=True)
        st.progress(risk_adj)
        st.caption(f"Kalibre edilmiş risk olasılığı: %{risk_adj*100:.2f}")

        if result["reasons"]:
            st.markdown("<div class='card-title' style='margin-top:14px;'>Etkili Faktörler</div>", unsafe_allow_html=True)
            for r in result["reasons"]:
                st.markdown(f"- {r}")

        st.markdown("<div class='divider'></div>", unsafe_allow_html=True)
        st.caption("Bu değerlendirme karar destek amaçlıdır; klinik tanı yerine geçmez.")

    st.markdown("</div>", unsafe_allow_html=True)


# =============================================================================
# MAIN
# =============================================================================
def main():
    hero()
    cnn_model, meta_model = sidebar_models()

    tabs = st.tabs(["Görüntü Tabanlı", "Metadata Tabanlı"])

    with tabs[0]:
        image_tab(cnn_model)

    with tabs[1]:
        meta_tab(meta_model)


if __name__ == "__main__":
    main()
