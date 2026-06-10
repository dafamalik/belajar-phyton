import streamlit as st
import requests
import io
import os
import time
from PIL import Image
from datetime import datetime

# ── Page config ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Imaji · Text to Image",
    page_icon="✦",
    layout="centered",
    initial_sidebar_state="expanded",
)

# ── Custom CSS ─────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Serif+Display:ital@0;1&family=DM+Sans:wght@300;400;500;600&family=JetBrains+Mono:wght@400;500&display=swap');

/* Root palette */
:root {
    --ink:     #0E0E12;
    --paper:   #F7F5F0;
    --accent:  #6C5CE7;
    --accent2: #A29BFE;
    --muted:   #9B9BA8;
    --border:  #E2E0DA;
    --success: #00B894;
    --danger:  #E17055;
}

/* ── Global reset ── */
html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
    background-color: var(--paper) !important;
    color: var(--ink) !important;
}

.stApp { background: var(--paper) !important; }

/* ── Hide Streamlit chrome ── */
#MainMenu, footer, header { visibility: hidden; }
.block-container { padding: 2.5rem 2rem 4rem !important; max-width: 820px; }

/* ── Sidebar ── */
section[data-testid="stSidebar"] {
    background: var(--ink) !important;
    border-right: none;
}
section[data-testid="stSidebar"] * {
    color: var(--paper) !important;
}
section[data-testid="stSidebar"] .stSelectbox label,
section[data-testid="stSidebar"] .stSlider label,
section[data-testid="stSidebar"] .stNumberInput label {
    color: var(--accent2) !important;
    font-size: 0.75rem;
    font-weight: 500;
    text-transform: uppercase;
    letter-spacing: 0.08em;
}
section[data-testid="stSidebar"] [data-baseweb="select"] > div {
    background: #1C1C24 !important;
    border-color: #3D3D4D !important;
    color: var(--paper) !important;
}

/* ── Hero header ── */
.hero {
    text-align: center;
    padding: 3rem 0 2.5rem;
    border-bottom: 1px solid var(--border);
    margin-bottom: 2.5rem;
}
.hero-mark {
    font-family: 'DM Serif Display', serif;
    font-size: 0.85rem;
    color: var(--accent);
    letter-spacing: 0.25em;
    text-transform: uppercase;
    margin-bottom: 0.75rem;
}
.hero-title {
    font-family: 'DM Serif Display', serif;
    font-size: 3.25rem;
    line-height: 1.05;
    color: var(--ink);
    margin: 0 0 0.9rem;
}
.hero-title em {
    font-style: italic;
    color: var(--accent);
}
.hero-sub {
    font-size: 1rem;
    color: var(--muted);
    font-weight: 300;
    max-width: 480px;
    margin: 0 auto;
    line-height: 1.6;
}

/* ── Prompt area ── */
.stTextArea textarea {
    font-family: 'DM Sans', sans-serif !important;
    font-size: 1rem !important;
    background: #fff !important;
    border: 1.5px solid var(--border) !important;
    border-radius: 12px !important;
    color: var(--ink) !important;
    padding: 1rem 1.1rem !important;
    line-height: 1.55 !important;
    transition: border-color 0.2s;
}
.stTextArea textarea:focus {
    border-color: var(--accent) !important;
    box-shadow: 0 0 0 3px rgba(108,92,231,0.12) !important;
}
.stTextArea label { display: none !important; }

/* ── Negative prompt ── */
.neg-label {
    font-size: 0.75rem;
    font-weight: 600;
    color: var(--muted);
    text-transform: uppercase;
    letter-spacing: 0.08em;
    margin-bottom: 0.35rem;
    margin-top: 1.25rem;
}

/* ── Prompt suggestions ── */
.suggestions {
    display: flex;
    flex-wrap: wrap;
    gap: 0.45rem;
    margin: 1rem 0 1.5rem;
}
.chip {
    background: #fff;
    border: 1px solid var(--border);
    border-radius: 100px;
    padding: 0.3rem 0.75rem;
    font-size: 0.78rem;
    color: var(--muted);
    cursor: pointer;
    transition: all 0.15s;
    font-family: 'JetBrains Mono', monospace;
}
.chip:hover { border-color: var(--accent); color: var(--accent); }

/* ── Generate button ── */
.stButton > button {
    background: var(--accent) !important;
    color: #fff !important;
    border: none !important;
    border-radius: 10px !important;
    padding: 0.75rem 2rem !important;
    font-family: 'DM Sans', sans-serif !important;
    font-weight: 600 !important;
    font-size: 0.95rem !important;
    letter-spacing: 0.02em !important;
    width: 100% !important;
    transition: all 0.2s !important;
    box-shadow: 0 4px 14px rgba(108,92,231,0.35) !important;
}
.stButton > button:hover {
    background: #5a4bd1 !important;
    transform: translateY(-1px) !important;
    box-shadow: 0 6px 20px rgba(108,92,231,0.45) !important;
}
.stButton > button:active { transform: translateY(0) !important; }

/* ── Result card ── */
.result-card {
    background: #fff;
    border: 1px solid var(--border);
    border-radius: 16px;
    overflow: hidden;
    margin-top: 2rem;
    box-shadow: 0 2px 16px rgba(0,0,0,0.06);
}
.result-header {
    padding: 0.85rem 1.2rem;
    border-bottom: 1px solid var(--border);
    display: flex;
    align-items: center;
    justify-content: space-between;
    background: var(--paper);
}
.result-label {
    font-size: 0.72rem;
    font-weight: 600;
    color: var(--muted);
    text-transform: uppercase;
    letter-spacing: 0.1em;
}
.result-tag {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.7rem;
    background: var(--ink);
    color: var(--accent2);
    padding: 0.2rem 0.55rem;
    border-radius: 6px;
}

/* ── Status messages ── */
.status-box {
    display: flex;
    align-items: center;
    gap: 0.65rem;
    padding: 0.85rem 1.1rem;
    border-radius: 10px;
    font-size: 0.9rem;
    font-weight: 500;
    margin: 1.25rem 0;
}
.status-loading {
    background: rgba(108,92,231,0.08);
    border: 1px solid rgba(108,92,231,0.2);
    color: var(--accent);
}
.status-error {
    background: rgba(225,112,85,0.08);
    border: 1px solid rgba(225,112,85,0.2);
    color: var(--danger);
}
.status-success {
    background: rgba(0,184,148,0.08);
    border: 1px solid rgba(0,184,148,0.2);
    color: var(--success);
}

/* ── API key input ── */
.stTextInput input {
    font-family: 'JetBrains Mono', monospace !important;
    font-size: 0.85rem !important;
    background: #1C1C24 !important;
    border: 1px solid #3D3D4D !important;
    border-radius: 8px !important;
    color: var(--paper) !important;
    padding: 0.6rem 0.8rem !important;
}
.stTextInput label { color: var(--accent2) !important; }

/* ── Divider text ── */
.section-label {
    font-size: 0.72rem;
    font-weight: 600;
    color: var(--muted);
    text-transform: uppercase;
    letter-spacing: 0.1em;
    margin: 1.75rem 0 0.6rem;
}

/* ── Slider ── */
.stSlider [data-baseweb="slider"] div[role="slider"] {
    background: var(--accent) !important;
}

/* ── Gallery grid ── */
.gallery-grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(160px, 1fr));
    gap: 0.75rem;
    margin-top: 1rem;
}
.gallery-item {
    border-radius: 10px;
    overflow: hidden;
    border: 1px solid var(--border);
    aspect-ratio: 1;
    background: #eee;
}

/* ── Tooltip-style info ── */
.info-text {
    font-size: 0.78rem;
    color: var(--muted);
    margin-top: 0.35rem;
    line-height: 1.5;
}

/* ── Tabs ── */
.stTabs [data-baseweb="tab-list"] {
    gap: 0.25rem;
    background: transparent;
    border-bottom: 1px solid var(--border);
    padding-bottom: 0;
}
.stTabs [data-baseweb="tab"] {
    font-family: 'DM Sans', sans-serif !important;
    font-size: 0.85rem !important;
    font-weight: 500 !important;
    color: var(--muted) !important;
    border-radius: 8px 8px 0 0 !important;
    padding: 0.5rem 1rem !important;
}
.stTabs [aria-selected="true"] {
    color: var(--accent) !important;
    background: rgba(108,92,231,0.07) !important;
}
</style>
""", unsafe_allow_html=True)

# ── Sidebar ────────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("### ✦ Imaji Settings")
    st.markdown("---")

    hf_token = st.text_input(
        "Hugging Face API Token",
        type="password",
        placeholder="hf_xxxxxxxxxxxx",
        help="Dapatkan token gratis di huggingface.co/settings/tokens"
    )
    st.markdown('<p class="info-text">Token gratis tersedia di <code>huggingface.co</code></p>', unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("**Model**")
    model_options = {
        "Stable Diffusion XL": "stabilityai/stable-diffusion-xl-base-1.0",
        "Stable Diffusion 2.1": "stabilityai/stable-diffusion-2-1",
        "Dreamlike Photoreal": "dreamlike-art/dreamlike-photoreal-2.0",
        "Deliberate v3": "XpucT/Deliberate",
        "Realistic Vision": "SG161222/Realistic_Vision_V5.1_noVAE",
    }
    selected_model_name = st.selectbox("Pilih model", list(model_options.keys()), index=0)
    selected_model = model_options[selected_model_name]

    st.markdown("---")
    st.markdown("**Image Settings**")
    width = st.select_slider("Width (px)", options=[512, 768, 1024], value=768)
    height = st.select_slider("Height (px)", options=[512, 768, 1024], value=768)
    guidance = st.slider("Guidance Scale", 1.0, 20.0, 7.5, 0.5,
                         help="Makin tinggi = lebih mengikuti prompt, tapi bisa terlalu rigid")
    steps = st.slider("Inference Steps", 10, 50, 30, 5,
                      help="Makin banyak step = detail lebih baik, tapi lebih lama")
    seed = st.number_input("Seed (-1 = random)", value=-1, min_value=-1, max_value=2**32-1)

    st.markdown("---")
    st.caption("Made with ❤️ using Streamlit + Hugging Face")

# ── Main content ───────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
  <div class="hero-mark">✦ AI Image Studio</div>
  <h1 class="hero-title">Turn words into<br><em>visuals</em></h1>
  <p class="hero-sub">Describe apa yang ada di pikiranmu — biarkan AI yang menggambarnya.</p>
</div>
""", unsafe_allow_html=True)

# ── Tabs ───────────────────────────────────────────────────────────────────────
tab_generate, tab_history = st.tabs(["✦ Generate", "◈ History"])

# ── History state ──────────────────────────────────────────────────────────────
if "history" not in st.session_state:
    st.session_state.history = []

# ════════════════════════════════════════════════════════════════════════════════
with tab_generate:

    # Prompt suggestions
    suggestions = [
        "a misty forest at dawn",
        "cyberpunk city rain neon",
        "portrait oil painting",
        "isometric tiny house",
        "deep ocean bioluminescent",
        "ancient ruins golden hour",
    ]
    st.markdown('<div class="suggestions">' +
                "".join(f'<span class="chip">{s}</span>' for s in suggestions) +
                '</div>', unsafe_allow_html=True)

    # Positive prompt
    prompt = st.text_area(
        "prompt",
        placeholder="Describe your image in detail… e.g. 'a lone astronaut sitting on a rocky moon surface watching a purple nebula, cinematic lighting, 4K, hyper-detailed'",
        height=120,
        label_visibility="collapsed"
    )

    # Negative prompt
    st.markdown('<div class="neg-label">Negative Prompt</div>', unsafe_allow_html=True)
    neg_prompt = st.text_area(
        "neg_prompt",
        value="blurry, low quality, ugly, deformed, watermark, text, bad anatomy",
        height=68,
        label_visibility="collapsed"
    )

    # Style modifier
    st.markdown('<div class="section-label">Style Modifier</div>', unsafe_allow_html=True)
    style_map = {
        "None": "",
        "Photorealistic": ", photorealistic, 8k resolution, sharp focus, RAW photo",
        "Cinematic": ", cinematic lighting, film grain, anamorphic lens, movie still",
        "Watercolor": ", watercolor painting, soft edges, artistic, paper texture",
        "Oil Painting": ", oil painting, impasto texture, museum quality, rich colors",
        "Anime / Manga": ", anime style, manga, Studio Ghibli inspired, cel shading",
        "Digital Art": ", digital art, concept art, trending on ArtStation, vibrant",
        "Pixel Art": ", pixel art, 16-bit, retro game style, low-poly",
        "Sketch": ", pencil sketch, hand-drawn, graphite, charcoal texture",
    }
    style_col, _ = st.columns([3, 1])
    with style_col:
        style_choice = st.selectbox("", list(style_map.keys()), label_visibility="collapsed")

    # Generate button
    generate_btn = st.button("✦ Generate Image", use_container_width=True)

    # ── Generation logic ───────────────────────────────────────────────────────
    if generate_btn:
        if not hf_token:
            st.markdown("""
            <div class="status-box status-error">
              ⚠ Masukkan Hugging Face API Token di sidebar terlebih dahulu.
            </div>""", unsafe_allow_html=True)
        elif not prompt.strip():
            st.markdown("""
            <div class="status-box status-error">
              ⚠ Prompt tidak boleh kosong.
            </div>""", unsafe_allow_html=True)
        else:
            full_prompt = prompt.strip() + style_map[style_choice]

            status_ph = st.empty()
            status_ph.markdown("""
            <div class="status-box status-loading">
              ⏳ Memproses prompt & menghubungi model… ini mungkin memerlukan 15–60 detik.
            </div>""", unsafe_allow_html=True)

            api_url = f"https://api-inference.huggingface.co/models/{selected_model}"
            headers = {"Authorization": f"Bearer {hf_token}"}

            payload = {
                "inputs": full_prompt,
                "parameters": {
                    "negative_prompt": neg_prompt,
                    "guidance_scale": guidance,
                    "num_inference_steps": steps,
                    "width": width,
                    "height": height,
                }
            }
            if seed != -1:
                payload["parameters"]["seed"] = int(seed)

            try:
                with st.spinner(""):
                    response = requests.post(api_url, headers=headers, json=payload, timeout=120)

                if response.status_code == 200:
                    img_bytes = response.content
                    image = Image.open(io.BytesIO(img_bytes))

                    status_ph.markdown("""
                    <div class="status-box status-success">
                      ✓ Gambar berhasil digenerate!
                    </div>""", unsafe_allow_html=True)

                    # Result card header
                    now = datetime.now().strftime("%H:%M:%S")
                    st.markdown(f"""
                    <div class="result-card">
                      <div class="result-header">
                        <span class="result-label">Output · {selected_model_name}</span>
                        <span class="result-tag">{width}×{height} · {now}</span>
                      </div>
                    </div>""", unsafe_allow_html=True)

                    st.image(image, use_container_width=True)

                    # Download
                    buf = io.BytesIO()
                    image.save(buf, format="PNG")
                    st.download_button(
                        label="⬇ Download PNG",
                        data=buf.getvalue(),
                        file_name=f"imaji_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png",
                        mime="image/png",
                        use_container_width=True,
                    )

                    # Save to history
                    st.session_state.history.append({
                        "prompt": full_prompt[:80] + ("…" if len(full_prompt) > 80 else ""),
                        "model": selected_model_name,
                        "size": f"{width}×{height}",
                        "image_bytes": img_bytes,
                        "ts": now,
                    })

                elif response.status_code == 503:
                    status_ph.markdown(f"""
                    <div class="status-box status-error">
                      ⏳ Model sedang dimuat (cold start). Tunggu 20–30 detik lalu coba lagi.
                    </div>""", unsafe_allow_html=True)
                elif response.status_code == 401:
                    status_ph.markdown("""
                    <div class="status-box status-error">
                      🔑 Token tidak valid. Periksa kembali Hugging Face API token-mu.
                    </div>""", unsafe_allow_html=True)
                else:
                    status_ph.markdown(f"""
                    <div class="status-box status-error">
                      ✕ Error {response.status_code}: {response.text[:200]}
                    </div>""", unsafe_allow_html=True)

            except requests.exceptions.Timeout:
                status_ph.markdown("""
                <div class="status-box status-error">
                  ⏱ Request timeout. Model mungkin sedang sibuk — coba lagi dalam beberapa saat.
                </div>""", unsafe_allow_html=True)
            except Exception as e:
                status_ph.markdown(f"""
                <div class="status-box status-error">
                  ✕ Terjadi error: {str(e)}
                </div>""", unsafe_allow_html=True)

# ════════════════════════════════════════════════════════════════════════════════
with tab_history:
    if not st.session_state.history:
        st.markdown("""
        <div style="text-align:center; padding:3rem 0; color:#9B9BA8;">
          <div style="font-size:2.5rem; margin-bottom:1rem;">◈</div>
          <p style="font-size:0.95rem;">Belum ada gambar yang digenerate.<br>
          Mulai dari tab <strong>Generate</strong>!</p>
        </div>""", unsafe_allow_html=True)
    else:
        st.markdown(f'<p class="section-label">{len(st.session_state.history)} image(s) this session</p>',
                    unsafe_allow_html=True)
        for i, item in enumerate(reversed(st.session_state.history)):
            with st.expander(f"[{item['ts']}] {item['prompt']}", expanded=(i == 0)):
                col1, col2 = st.columns([2, 1])
                with col1:
                    st.image(Image.open(io.BytesIO(item["image_bytes"])), use_container_width=True)
                with col2:
                    st.markdown(f"**Model:** {item['model']}")
                    st.markdown(f"**Size:** {item['size']}")
                    buf = io.BytesIO(item["image_bytes"])
                    st.download_button(
                        "⬇ Download",
                        data=buf,
                        file_name=f"imaji_{item['ts'].replace(':','')}.png",
                        mime="image/png",
                        key=f"dl_{i}",
                    )
