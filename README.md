# 🎨 AI Art Generator - Complete Setup & Usage Guide

A complete, production-ready AI-powered digital art generator application using Streamlit and Stable Diffusion. Generate stunning images from text prompts with advanced customization options.

## 📋 Table of Contents
- [Features](#features)
- [Requirements & System Setup](#requirements--system-setup)
- [Installation](#installation)
- [Usage](#usage)
- [Troubleshooting](#troubleshooting)
- [Performance Optimization](#performance-optimization)
- [Advanced Configuration](#advanced-configuration)

---

## ✨ Features

### Core Features
✅ **Text-to-Image Generation** - Generate images from detailed text prompts  
✅ **Image-to-Image Transformation** - Modify existing images with AI  
✅ **Image Download** - Save generated images as PNG files  
✅ **Preset Styles** - Quick style application (anime, realistic, oil painting, etc.)  
✅ **Advanced Parameters** - Control inference steps, guidance scale, dimensions  
✅ **Reproducibility** - Seed control for consistent results  
✅ **GPU Acceleration** - CUDA support for 10-50x faster generation  
✅ **Model Caching** - Load model once, reuse across sessions  
✅ **Error Handling** - Comprehensive error messages and validation  
✅ **Clean UI** - User-friendly Streamlit interface  

### Preset Styles Included
- Anime - Anime art style with expressive details
- Realistic - Photorealistic professional photography
- Oil Painting - Classical oil painting aesthetic
- Digital Art - Vibrant modern digital illustration
- Cyberpunk - Futuristic neon aesthetic
- Fantasy - Magical mystical scenes
- Watercolor - Soft artistic watercolor style
- Steampunk - Victorian mechanical aesthetic

---

## 📊 Requirements & System Setup

### Minimum System Requirements
- **CPU**: Any modern multi-core processor
- **RAM**: 8GB minimum (16GB recommended for smooth generation)
- **Storage**: 5-10GB for model and dependencies
- **Python**: 3.8 or higher

### Recommended Setup for Best Performance
- **GPU**: NVIDIA GPU with CUDA capability (RTX 2060 or better recommended)
- **VRAM**: 2GB minimum (6GB+ recommended for 512x512 images)
- **RAM**: 16GB
- **Storage**: SSD with 15GB free space

### Check Your GPU Capability
```bash
# Check if NVIDIA GPU and CUDA are available
python -c "import torch; print(torch.cuda.is_available()); print(torch.cuda.get_device_name(0) if torch.cuda.is_available() else 'No GPU')"
```

### Install CUDA (if you have an NVIDIA GPU)
1. **Visit**: https://developer.nvidia.com/cuda-downloads
2. **Download**: CUDA 11.8 or later
3. **Install cuDNN**: https://developer.nvidia.com/cudnn
4. **Add to PATH**: Ensure CUDA bin folder is in your system PATH

---

## 🚀 Installation

### Step 1: Clone or Download the Project
```bash
# Navigate to your project directory
cd c:\Users\hp\OneDrive\Desktop\python\GenAi_art_maker
```

### Step 2: Create Virtual Environment (Recommended)
```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

### Step 3: Install Dependencies

#### Option A: CPU-Only Installation (Slower)
```bash
pip install streamlit pillow diffusers transformers accelerate safetensors numpy
```

#### Option B: GPU Installation with CUDA (Recommended for NVIDIA GPUs)
```bash
# For CUDA 11.8
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118

# Then install other dependencies
pip install -r requirements.txt
```

#### Option C: Using Requirements File (Easiest)
```bash
pip install -r requirements.txt
```

### Step 4: Install Optional Performance Package
For significantly faster generation on GPU:
```bash
pip install xformers
```

---

## 🎯 Usage

### Running the Application
```bash
streamlit run art_generator.py
```

The application will open in your default browser at `http://localhost:8501`

### Basic Workflow

#### 🖼️ Text-to-Image Generation Tab
1. **Enter Prompt**: Describe the image you want to generate
2. **Apply Style (Optional)**: Select a preset style or use quick presets
3. **Enter Negative Prompt**: Specify what you DON'T want
4. **Adjust Parameters** (Optional):
   - **Inference Steps**: 20-50 (higher = better quality, slower)
   - **Guidance Scale**: 7.5-15 (how strictly to follow prompt)
   - **Image Size**: 256x256 to 640x640
   - **Seed**: -1 for random, or specific number for reproducibility
5. **Click Generate**: Wait for image generation
6. **Download**: Use Download button to save as PNG

#### 🎭 Image-to-Image Transformation Tab
1. **Upload Image**: Choose an image to transform
2. **Enter Prompt**: Describe how to transform the image
3. **Set Strength**: 0.1-1.0 (higher = more transformation)
4. **Adjust Parameters**: Same as text-to-image
5. **Transform**: Generate transformed image
6. **Download**: Save the result

### Example Prompts

**Realistic Photography**:
```
A majestic bald eagle soaring over snow-capped mountains during golden hour sunset, 
photorealistic, 8k, professional photography, detailed, cinematic lighting
```

**Anime Style**:
```
A cute character with big eyes, kawaii anime style, beautiful, expressive, 
colorful background, highly detailed, professional animation
```

**Oil Painting**:
```
Starry night over a peaceful village, oil painting style in the style of Van Gogh, 
brushstrokes, classical, artistic, beautiful
```

**Cyberpunk Scene**:
```
Futuristic cyberpunk city street at night, neon lights, flying cars, detailed, 
moody atmosphere, dark, sci-fi, highly detailed, 8k
```

---

## 🔧 Configuration

### Adjust Model Quality vs Speed

**Fast Generation (10-20 steps)**:
```
- Inference Steps: 15
- Guidance Scale: 7.5
- Image Size: 384x384
```

**Balanced (25-35 steps)**:
```
- Inference Steps: 30 (default)
- Guidance Scale: 7.5
- Image Size: 512x512
```

**High Quality (40-50 steps)**:
```
- Inference Steps: 50
- Guidance Scale: 12.0
- Image Size: 640x640
```

### Modify Model Settings
Edit `art_generator.py` to change default model or settings:

```python
# Change model (line ~38)
MODEL_ID = "runwayml/stable-diffusion-v1-5"

# Available alternatives:
# MODEL_ID = "stabilityai/stable-diffusion-2"
# MODEL_ID = "stabilityai/stable-diffusion-2-1"

# Adjust memory optimization (around line 95)
# Uncomment this line for extreme memory optimization (much slower):
# pipeline.enable_sequential_cpu_offload()

# Increase or decrease default values (lines 276-301)
```

---

## ⚡ Performance Optimization

### GPU Optimization (NVIDIA CUDA)

1. **Enable xformers** (if installed):
   ```bash
   pip install xformers
   ```
   This automatically enables in the app for 30-40% speedup.

2. **Reduce Image Resolution**:
   - Start with 384x384 or 512x512 instead of 640x640

3. **Lower Step Count**:
   - 20-25 steps instead of 30-50 for faster generation

4. **Lower Guidance Scale**:
   - Use 7.5 instead of 15 for faster generation

### Memory Management

**If running out of VRAM**:
1. Reduce image dimensions
2. Uncomment `pipeline.enable_sequential_cpu_offload()` in code
3. Reduce step count
4. Close other GPU applications

**Example for 2GB VRAM**:
```python
# In art_generator.py around line 95
pipeline.enable_sequential_cpu_offload()  # Uncomment this
```

### CPU Optimization

For CPU-only systems:
1. **Set lower step count**: 15-20
2. **Use smaller images**: 384x384 maximum
3. **Accept longer wait times**: 5-15 minutes per image

---

## 🐛 Troubleshooting

### Issue: "CUDA out of memory"
**Solution**:
```bash
# Reduce image size to 384x384
# Reduce steps to 15-20
# Enable sequential CPU offload (line 95):
pipeline.enable_sequential_cpu_offload()
```

### Issue: "Model failed to load"
**Solution**:
```bash
# Clear cache and retry
python -c "import torch; torch.cuda.empty_cache()"

# Or clear hugging face cache
rm -rf ~/.cache/huggingface/hub
```

### Issue: "CUDA is not available" but I have GPU
**Solution**:
```bash
# Verify PyTorch CUDA support
python -c "import torch; print(torch.cuda.is_available())"

# If False, reinstall PyTorch with CUDA:
pip uninstall torch torchvision torchaudio
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118
```

### Issue: Very slow generation (CPU fallback)
Check if using CPU:
```bash
# First line of console output should show device
# Should say "CUDA available" or "CPU: Running on CPU"
```

### Issue: Streamlit won't start
```bash
# Check port is available
streamlit run art_generator.py --server.port=8502

# Or clear streamlit cache
streamlit cache clear
```

### Issue: Python version incompatibility
```bash
# Check Python version
python --version

# Ensure 3.8 or higher
# If needed, download from python.org
```

---

## 📖 Detailed Parameter Guide

### Inference Steps
- **Range**: 10-50
- **Default**: 30
- **Effect**: More steps = better quality & more details
- **Trade-off**: Higher values are slower (exponentially)
- **Typical values**:
  - 15-20: Fast preview quality
  - 25-35: Good balance
  - 40-50: High quality (takes 2-3x longer)

### Guidance Scale
- **Range**: 1.0-20.0
- **Default**: 7.5
- **Effect**: How closely to follow the text prompt
- **Lower values** (1-3): More creative freedom, less prompt-dependent
- **Higher values** (12-15): Very strict adherence to prompt
- **Sweet spot**: 7.5-8.5 for most use cases

### Strength (Image-to-Image only)
- **Range**: 0.1-1.0
- **Effect**: How much to change the input image
- **0.1-0.3**: Subtle changes, preserves original
- **0.5-0.7**: Moderate transformation (recommended)
- **0.8-1.0**: Significant changes, almost new image

### Image Dimensions
- **Options**: 256×256, 384×384, 512×512, 576×576, 640×640
- **Smaller** (256-384): Faster, less detail, less VRAM
- **Medium** (512): Good balance
- **Larger** (576-640): Most detail, slower, more VRAM

### Seed
- **-1**: Random (different image each time)
- **Specific number**: Same seed = same image
- **Use case**: Reproducibility and fine-tuning

---

## 🎓 Prompt Writing Guide

### Structure of Good Prompts
```
[Subject] [Adjectives] [Style] [Quality] [Effects]
```

### Example Breakdown
```
A young woman with flowing golden hair, 
(subject: young woman with flowing golden hair)

wearing an ethereal white dress,
(additional details)

in a misty forest at dawn,
(setting)

fantasy art style, 
(style)

highly detailed, 
(quality)

soft lighting, 
(effects)

oil painting, 
(artistic medium)

trending on Artstation, concept art
(popularity/reference)
```

### Negative Prompt Examples
Always include quality negatives:
```
blurry, distorted, low quality, amateur, pixelated, 
oversaturated, undersaturated, ugly, deformed, 
malformed, bad proportions, text, watermark
```

---

## 💾 File Structure

```
GenAi_art_maker/
├── art_generator.py          # Main application
├── requirements.txt          # Python dependencies
└── README.md                 # This file
```

---

## 🚀 Future Enhancements

Possible improvements:
- [ ] Support for other models (v2.1, XL, etc.)
- [ ] Batch generation
- [ ] Image editing/inpainting
- [ ] LoRA fine-tuning support
- [ ] WebUI deployment
- [ ] API backend for mobile frontend
- [ ] User history & favorites
- [ ] Social sharing integration

---

## 📄 License & Attribution

- **Stable Diffusion**: Licensed under OpenRAIL, created by Stability AI
- **Hugging Face Diffusers**: Open source
- **Streamlit**: Free and open source

---

## 📞 Support & Resources

### Useful Links
- **Hugging Face Diffusers Docs**: https://huggingface.co/docs/diffusers
- **Stable Diffusion Repo**: https://huggingface.co/runwayml/stable-diffusion-v1-5
- **Streamlit Docs**: https://docs.streamlit.io
- **CUDA Setup**: https://developer.nvidia.com/cuda-downloads
- **PyTorch Docs**: https://pytorch.org

### Common Issues & Solutions
See **Troubleshooting** section above for common problems and their solutions.

---

## 💝 Contributing & Feedback

Found a bug or have suggestions? Consider:
1. Checking existing issues
2. Creating a detailed bug report
3. Proposing enhancements

---

## 📝 Version History

### v1.0 (Initial Release)
- ✅ Text-to-image generation
- ✅ Image-to-image transformation
- ✅ Preset styles
- ✅ Full parameter control
- ✅ GPU acceleration
- ✅ Model caching
- ✅ Download functionality
- ✅ Error handling
- ✅ User-friendly UI

---

**Happy Creating! 🎨✨**

For the best experience, use an NVIDIA GPU with CUDA support for 10-50x faster generation compared to CPU.
