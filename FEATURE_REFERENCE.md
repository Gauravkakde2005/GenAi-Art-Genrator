# 🎨 AI Art Generator - Feature Reference & Quick Commands

## 📦 All Files in Your Project

```
GenAi_art_maker/
├── 📄 art_generator.py          Main application (1000+ lines, fully commented)
├── 📄 requirements.txt          All Python dependencies with versions
├── 📄 README.md                 Complete documentation (25+ min read)
├── 📄 QUICKSTART.md             5-minute setup guide
├── 📄 TROUBLESHOOTING.md        Advanced troubleshooting & optimization
├── 📄 PROJECT_SUMMARY.md        Project overview & features
├── 📄 FEATURE_REFERENCE.md      This file - quick command reference
└── 📄 INSTALLATION_STEPS.md     Step-by-step detailed installation
```

---

## ⚡ Quick Commands

### Initial Setup (First Time Only)
```bash
# Navigate to project
cd c:\Users\hp\OneDrive\Desktop\python\GenAi_art_maker

# Create virtual environment
python -m venv venv

# Activate virtual environment
venv\Scripts\activate

# Install dependencies (GPU recommended)
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118
pip install streamlit pillow diffusers transformers accelerate safetensors

# Verify installation
python -c "import torch; print('CUDA:', torch.cuda.is_available())"
```

### Running the Application
```bash
# Standard run
streamlit run art_generator.py

# With debug logging
streamlit run art_generator.py --logger.level=debug

# On different port
streamlit run art_generator.py --server.port=8502

# Advanced: Run with custom config
streamlit run art_generator.py --client.toolbarMode=minimal
```

### Maintenance Commands
```bash
# Clear Streamlit cache
streamlit cache clear

# Update dependencies
pip install --upgrade torch torchvision diffusers transformers

# Check GPU status
python -c "import torch; print(torch.cuda.is_available()); print(torch.cuda.get_device_name(0))"

# Check VRAM
python -c "import torch; print(torch.cuda.mem_get_info())"

# Clear CUDA cache
python -c "import torch; torch.cuda.empty_cache()"

# Clear Hugging Face cache
python -c "import shutil; shutil.rmtree('~/.cache/huggingface')"
```

---

## 🎛️ UI Parameter Reference

### Text-to-Image Generation
```
┌─────────────────────────────────────────────┐
│           TEXT-TO-IMAGE GENERATOR            │
├─────────────────────────────────────────────┤
│ 📝 Your Prompt                              │
│ [Enter your image description...]           │
│                                              │
│ 🎨 Apply a preset style                    │
│ [Dropdown: None, Anime, Realistic, ...]    │
│                                              │
│ ❌ What to Avoid (Negative Prompt)          │
│ [blurry, distorted, low quality, ...]      │
│                                              │
│ ⚙️ Generation Parameters                    │
│ ├─ Inference Steps: [10────30────50]       │
│ ├─ Guidance Scale:  [1.0──7.5──20.0]       │
│ ├─ Height:         [256, 384, 512, ...]    │
│ ├─ Width:          [256, 384, 512, ...]    │
│ └─ Seed:           [-1 (random)____________]│
│                                              │
│ [🎨 Generate Image] [📥 Download]          │
│                                              │
│ 🖼️ Generated Image Display Area             │
└─────────────────────────────────────────────┘
```

### Image-to-Image Transformation
```
┌─────────────────────────────────────────────┐
│        IMAGE-TO-IMAGE TRANSFORMER            │
├─────────────────────────────────────────────┤
│ 📤 Upload Base Image                       │
│ [Choose image to transform...]              │
│ [Original Image Preview]                    │
│                                              │
│ 📝 Transform Prompt                        │
│ [Describe transformation...]                │
│                                              │
│ ⚙️ Parameters                               │
│ ├─ Steps:      [10────20────50]            │
│ ├─ Guidance:   [1.0──7.5──20.0]            │
│ ├─ Strength:   [0.1──0.7────1.0]           │
│ ├─ Seed:       [-1 (random)____________]    │
│                                              │
│ [🎭 Transform Image]                       │
│                                              │
│ [Original] [Transformed]                    │
│ [📥 Download Transformed Image]             │
└─────────────────────────────────────────────┘
```

---

## 🎯 Parameter Tuning Guide

### Inference Steps
```
Performance:
5 steps    ████░░░░░░ Fastest (low quality)
15 steps   ████████░░ Fast (acceptable)
30 steps   ████████████████░░░░ Balanced (default)
50 steps   ██████████████████████████░░ Slow (high quality)

Sweet Spot: 25-35 steps for best quality/speed balance
```

### Guidance Scale
```
Creative Freedom:
1-3        ████████████░░░░░░░░░░ Very creative, ignores prompt
5-7        ████████████████░░░░░░ Creative, follows prompt loosely
7.5-9      ████████████████████░░ Balanced (default)
12-15      ████████████████████░░ Very strict to prompt
18-20      ██████████████████████ Extremely strict (can be odd)

Sweet Spot: 7.5-8.5 for most use cases
```

### Image Dimensions
```
Resolution vs Speed vs Detail:
256×256    ████░░░░░░░░░░░░░ Fastest, least detail
384×384    ████████░░░░░░░░░ Good balance
512×512    ████████████░░░░░ Recommended (default)
576×576    ████████████████░░ Good quality
640×640    ████████████████░░ Most detail, slowest

Aspect Ratios Supported: Square (1:1), Custom ratios supported
```

### Strength (Image-to-Image)
```
Transformation Level:
0.1-0.3    ████░░░░░░░░░░░░░░░░ Subtle changes
0.4-0.6    ████████░░░░░░░░░░░░ Moderate changes
0.7-0.8    ████████████░░░░░░░░ Significant changes (recommended)
0.9-1.0    ████████████████░░░░ Major transformation

Sweet Spot: 0.65-0.75 for balanced transformation
```

---

## 🎨 Preset Styles Quick Reference

| Style | Effect | Best For |
|-------|--------|----------|
| **None** | No style applied | Baseline testing |
| **Anime** | Expressive, colorful, anime aesthetic | Characters, fantasy, illustration |
| **Realistic** | Photorealistic, professional quality | Landscapes, portraits, products |
| **Oil Painting** | Classical brushstrokes, artistic | Landscapes, still life, classical |
| **Digital Art** | Vibrant, modern digital style | Fantasy, sci-fi, contemporary art |
| **Cyberpunk** | Neon, futuristic, dark, moody | Sci-fi, urban, dystopian |
| **Fantasy** | Magical, mystical, epic scenes | Characters, landscapes, adventure |
| **Watercolor** | Soft, dreamy, artistic watercolor | Landscapes, abstract, gentle scenes |
| **Steampunk** | Victorian, mechanical, intricate | Mechanical designs, alternative history |

---

## 📊 Performance Profiles

### Profile 1: Maximum Speed
```
Use When: Quick previews, testing prompts, CPU-only systems
Settings:
  - Steps: 15
  - Guidance: 7.5
  - Dimensions: 384×384
  - Strength: 0.6 (img2img)
Expected Time: 30-120 seconds (GPU), 5-10 min (CPU)
Quality: ⭐⭐⭐
```

### Profile 2: Balanced (Default)
```
Use When: Regular creation, good quality needed
Settings:
  - Steps: 30
  - Guidance: 7.5
  - Dimensions: 512×512
  - Strength: 0.7 (img2img)
Expected Time: 60-120 seconds (GPU), 10-15 min (CPU)
Quality: ⭐⭐⭐⭐
```

### Profile 3: Maximum Quality
```
Use When: Final product, high quality needed, time available
Settings:
  - Steps: 50
  - Guidance: 12.0
  - Dimensions: 640×640
  - Strength: 0.8 (img2img)
Expected Time: 150-300 seconds (GPU), 20-30 min (CPU)
Quality: ⭐⭐⭐⭐⭐
```

---

## 💡 Prompt Engineering Tips

### Structure: [Subject] + [Adjectives] + [Style] + [Quality] + [Effects]

### Good Prompt Examples
```
Low Detail Prompt:
"A sunset over mountains"

Better Prompt:
"A majestic sunset over snow-capped mountains, 
dramatic clouds, warm colors, peaceful"

Best Prompt:
"A majestic sunset over snow-capped mountains during golden hour,
dramatic clouds painted in orange and purple, peaceful landscape,
photorealistic, 8k, professional photography, detailed, cinematic lighting"
```

### Negative Prompt Examples
```
Basic Negatives:
"blurry, low quality, distorted"

Good Negatives:
"blurry, distorted, low quality, amateur, pixelated,
oversaturated, ugly, deformed, bad proportions"

Complete Negatives:
"blurry, distorted, low quality, amateur, pixelated,
oversaturated, undersaturated, ugly, deformed, malformed,
bad proportions, text, watermark, cropped, censored"
```

### Style Keywords
```
Photography: photorealistic, professional photography, 8k, detailed
Painting: oil painting, acrylic, watercolor, brushstrokes, artistic
Illustration: digital art, illustration, cartoon, anime, comic
Effects: cinematic lighting, dramatic, moody, ethereal, glowing
Quality: highly detailed, sharp focus, trending on Artstation, award-winning
```

---

## 🔍 Troubleshooting Flowchart

```
Application Won't Start
├─ Check Python: python --version
├─ Check venv: venv\Scripts\activate
├─ Check install: pip list | findstr streamlit
└─ Reinstall: pip install -r requirements.txt

CUDA Not Available
├─ Check GPU: nvidia-smi
├─ Check CUDA in PATH: echo %CUDA_PATH%
├─ Install CUDA: https://developer.nvidia.com/cuda-downloads
└─ Reinstall PyTorch: pip install torch --index-url ...

Out of Memory
├─ Reduce dimensions to 384×384
├─ Reduce steps to 15-20
├─ Enable CPU offload: (uncomment line in code)
└─ Use smaller model

Model Download Failing
├─ Check internet: ping huggingface.co
├─ Clear cache: python -c "import shutil; shutil.rmtree(...)"
├─ Manual download: python -c "from diffusers import ..."
└─ Check ~10GB space available

Slow Generation
├─ Verify GPU used: check console output
├─ Reduce quality: fewer steps, smaller size
├─ Reduce background processes
└─ Update drivers: nvidia.com/downloads
```

---

## 🔄 Workflow Examples

### Workflow 1: Generate Similar Images
```
1. Generate image with seed = -1 (random)
2. If you like it, note the seed displayed
3. Adjust prompt slightly
4. Use same seed
5. Repeat steps 3-4
```

### Workflow 2: Style Exploration
```
1. Enter base prompt
2. Try each preset style one by one
3. Note which style you prefer
4. Customize that style further
5. Fine-tune negative prompts
```

### Workflow 3: Image Transformation
```
1. Upload your own image
2. Try different transformation prompts
3. Adjust strength (0.6 = subtle, 0.8 = major)
4. Use same seed for reproducibility
5. Refine based on results
```

### Workflow 4: Batch Generation
```
1. Write base prompt
2. Create 3-5 prompt variations
3. Generate each with different seeds
4. Compare quality and style
5. Download best versions
```

---

## 📈 Quality Improvement Checklist

- [ ] **Detailed Prompt**: Use 3-5 adjectives, not just 1-2 words
- [ ] **Style Reference**: Include style (e.g., "oil painting", "anime")
- [ ] **Quality Mention**: Add "highly detailed", "professional", "8k"
- [ ] **Negative Prompt**: Always include common negative words
- [ ] **Sufficient Steps**: Use 30+ for good quality
- [ ] **Appropriate Guidance**: Typically 7.5-8.5 works best
- [ ] **Adequate Size**: 512×512 or larger preferred
- [ ] **Consistent Seed**: Use specific seed for reproducibility
- [ ] **Effects/Mood**: Include lighting, mood, atmosphere
- [ ] **Reference Artist**: Mention artist style if desired

---

## 🎓 Learning Resources

### In This Project
- **art_generator.py**: Complete implementation with comments
- **README.md**: Full feature documentation
- **CODE PATTERNS**: Shows Streamlit best practices

### External Resources
- **Stable Diffusion**: https://huggingface.co/blog/stable_diffusion
- **Prompt Guide**: https://www.promptcraft.ai/
- **Diffusers Docs**: https://huggingface.co/docs/diffusers
- **Streamlit**: https://docs.streamlit.io/

---

## ✨ Pro Tips

1. **Bookmark good prompts**: Save ones that work well
2. **Use batch generation**: Create multiple variations and compare
3. **Document settings**: Note which parameters gave best results
4. **Experiment systematically**: Change one parameter at a time
5. **Use negative prompts extensively**: Often makes bigger difference than positive
6. **Reference real images**: Study photos/art for better prompt writing
7. **Iterate**: Generate > Evaluate > Refine > Repeat
8. **Share feedback**: Track which aspects worked best

---

## 🚀 Advanced Usage (Custom Modifications)

### Add New Style
Edit `art_generator.py` line ~28:
```python
PRESET_STYLES = {
    "MyStyle": ", your style keywords, specific details",
    ...
}
```

### Change Default Steps
Edit `art_generator.py` line ~244:
```python
value=20,  # Change from 30 to your preferred default
```

### Use Different Model
Edit `art_generator.py` line ~38:
```python
MODEL_ID = "other/model-name"
```

### Disable Safety Checker (Already Done)
Already optimized for speed in provided code.

---

## 📞 When Something Goes Wrong

1. **Read the error message carefully** - It tells you exactly what's wrong
2. **Check TROUBLESHOOTING.md** - Most issues covered there
3. **Search terminal output** - Look for clues in the console
4. **Google the error** - Stack Overflow has solutions for most issues
5. **Check project GitHub** - https://github.com/huggingface/diffusers/issues

---

**🎉 You're now ready to create amazing AI art! Start with: `streamlit run art_generator.py` 🚀**

For questions: Check README.md → QUICKSTART.md → TROUBLESHOOTING.md → PROJECT_SUMMARY.md
