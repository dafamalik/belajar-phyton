# ✦ Imaji — Text to Image Generator

Aplikasi **Text-to-Image** berbasis Python + Streamlit yang menggunakan model-model diffusion dari Hugging Face secara gratis.

---

## 🚀 Cara Setup & Menjalankan

### 1. Clone / Download proyek ini
```bash
# Pastikan semua file ada di folder yang sama:
# app.py, requirements.txt, README.md
```

### 2. Buat virtual environment (opsional tapi disarankan)
```bash
python -m venv venv
source venv/bin/activate      # Linux/macOS
venv\Scripts\activate         # Windows
```

### 3. Install dependensi
```bash
pip install -r requirements.txt
```

### 4. Dapatkan Hugging Face API Token (GRATIS)
1. Daftar di [huggingface.co](https://huggingface.co)
2. Buka **Settings → Access Tokens**
3. Klik **New token** → pilih role `read`
4. Copy token-nya (format: `hf_xxxxxx`)

### 5. Jalankan aplikasi
```bash
streamlit run app.py
```

Buka browser di `http://localhost:8501`

---

## 📋 Fitur

| Fitur | Detail |
|---|---|
| **Multi-model** | SDXL, SD 2.1, Dreamlike, Deliberate, Realistic Vision |
| **Style Modifier** | Photorealistic, Cinematic, Watercolor, Anime, Pixel Art, dll |
| **Negative Prompt** | Kontrol kualitas output |
| **Guidance Scale** | Atur seberapa ketat mengikuti prompt |
| **Inference Steps** | Kontrol kualitas vs kecepatan |
| **Custom Seed** | Reproduksi gambar yang sama |
| **History Tab** | Lihat semua gambar yang sudah digenerate |
| **Download PNG** | Simpan hasil gambar |

---

## ⚡ Tips Prompt yang Bagus

- **Deskriptif**: "a majestic lion sitting on a mountain cliff, golden hour lighting, photorealistic, 8K"
- **Tambah style**: "oil painting", "anime style", "cinematic shot"
- **Lighting**: "soft diffused light", "neon glow", "dramatic shadows"
- **Camera**: "close-up portrait", "wide angle", "aerial view"

---

## ❓ Troubleshooting

**Model loading (503 error)**: Model cold start. Tunggu 20-30 detik, coba lagi.

**Token tidak valid (401)**: Cek ulang token HF di sidebar.

**Timeout**: Model SDXL cukup berat. Coba SD 2.1 yang lebih ringan.

---

## 📦 Dependencies

- `streamlit` — UI framework
- `requests` — HTTP client untuk Hugging Face API
- `Pillow` — Image processing
