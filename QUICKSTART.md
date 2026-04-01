# ⚡ Quick Start Guide - 5 Minutes to Image Generation

## 1️⃣ Install Python (if not already installed)
Download from: https://www.python.org/downloads/ (version 3.8+)

## 2️⃣ Open Command Prompt/Terminal
```
cd c:\Users\hp\OneDrive\Desktop\python\GenAi_art_maker
```

## 3️⃣ Create Virtual Environment
```bash
python -m venv venv
venv\Scripts\activate
```

## 4️⃣ Install Dependencies (Choose ONE)

### For NVIDIA GPU (Recommended - Much Faster) 🚀
```bash
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118
pip install streamlit pillow diffusers transformers accelerate safetensors
```

### For CPU Only (Slower) 🐢
```bash
pip install streamlit pillow diffusers transformers accelerate safetensors torch torchvision
```

## 5️⃣ Launch Application
```bash
streamlit run art_generator.py
```

✅ Opens automatically in your browser at http://localhost:8501

---

## 🎨 Generate Your First Image

1. **Go to "Text-to-Image" tab**
2. **Enter prompt**: "A beautiful sunset over mountains"
3. **Add style** (optional): Select "Realistic" preset
4. **Click "Generate Image"**
5. **Download**: Click download button to save PNG
6. **Adjust settings**: Try different parameters for different results

---

## ⚡ Performance Tips

| Action | Speed | Quality |
|--------|-------|---------|
| Use GPU | 30-120 sec | ⭐⭐⭐⭐⭐ |
| Use CPU | 5-15 min | ⭐⭐⭐ |
| Smaller image (384×384) | Faster | ⭐⭐⭐ |
| Larger image (640×640) | Slower | ⭐⭐⭐⭐⭐ |
| Fewer steps (15) | Faster | ⭐⭐⭐ |
| More steps (50) | Slower | ⭐⭐⭐⭐⭐ |

---

## 🆘 Quick Fixes

**"CUDA not available"** → Install CUDA from nvidia.com and reinstall PyTorch

**"Out of memory"** → Reduce image size to 384×384 or steps to 15

**"Model won't load"** → Check internet connection (first run downloads model)

**"Port in use"** → Run: `streamlit run art_generator.py --server.port=8502`

---

## 📚 Next Steps

For detailed guide, see **README.md** for:
- Full parameter explanations
- Troubleshooting guide
- Prompt writing tips
- Advanced optimizations
- All features documentation

---

**Ready? Run: `streamlit run art_generator.py` 🚀**
