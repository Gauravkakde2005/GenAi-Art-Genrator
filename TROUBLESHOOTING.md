# 🔧 Advanced Troubleshooting & Configuration Guide

## 🎯 Table of Contents
1. [GPU/CUDA Issues](#gpucuda-issues)
2. [Memory Optimization](#memory-optimization)
3. [Installation Problems](#installation-problems)
4. [Runtime Errors](#runtime-errors)
5. [Performance Tuning](#performance-tuning)
6. [Advanced Configurations](#advanced-configurations)

---

## 🎮 GPU/CUDA Issues

### Issue: "CUDA available: False" but I have NVIDIA GPU

#### Step 1: Verify GPU Driver
```bash
# Windows: Open NVIDIA Control Panel and check driver version
# Or run in command prompt:
nvidia-smi
```

If `nvidia-smi` doesn't work, download latest driver from:
https://www.nvidia.com/Download/driverDetails.aspx

#### Step 2: Install CUDA Toolkit
1. Download from: https://developer.nvidia.com/cuda-downloads
2. Select: Windows → x86_64 → Windows 10/11 → .exe (local) → Download
3. Run installer and select "Express Installation"
4. Restart computer

#### Step 3: Reinstall PyTorch with CUDA
```bash
# Remove old PyTorch
pip uninstall torch torchvision torchaudio -y

# Install with CUDA 11.8
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118

# Verify installation
python -c "import torch; print('CUDA:', torch.cuda.is_available()); print('Device:', torch.cuda.get_device_name(0))"
```

#### Step 4: Install cuDNN (optional but recommended for speed)
1. Download from: https://developer.nvidia.com/cudnn
2. Extract and copy files to CUDA folder
3. Add CUDA to PATH environment variable

---

### Issue: CUDA Available but Using CPU

```bash
# Check what's happening
python -c "
import torch
print('CUDA Available:', torch.cuda.is_available())
print('CUDA Device:', torch.cuda.get_device_name(0) if torch.cuda.is_available() else 'None')
print('PyTorch Version:', torch.__version__)
"

# If not using GPU despite CUDA availability, check:
# 1. Application code explicitly sets device to CPU
# 2. Not enough VRAM (app falls back to CPU)
```

---

### Issue: "CUDA out of memory" Error

```
RuntimeError: CUDA out of memory. Tried to allocate X.XX GiB. GPU has Y.XX GiB.
```

#### Solution 1: Reduce Image Resolution
Edit these lines in `art_generator.py`:
```python
# Line ~274: Change default width
image_width = st.selectbox(
    "Image Width",
    [256, 384, 512],  # Remove 576, 640
    index=1,  # Default to 384 instead of 512
)

# Line ~267: Change default height
image_height = st.selectbox(
    "Image Height",
    [256, 384, 512],  # Remove 576, 640
    index=1,  # Default to 384 instead of 512
)
```

#### Solution 2: Reduce Step Count
```python
# Line ~244
num_steps = st.slider(
    "Inference Steps",
    min_value=10,
    max_value=40,  # Changed from 50
    value=20,      # Changed from 30
)
```

#### Solution 3: Enable Memory Optimization
Uncomment this line in `art_generator.py` (around line 95):
```python
pipeline.enable_sequential_cpu_offload()
```

This is SLOWER but uses much less VRAM.

#### Solution 4: Use DifferentModel
Use lightweight model in `art_generator.py` (line ~38):
```python
# Change from Stable Diffusion v1.5 to more lightweight version
MODEL_ID = "stabilityai/stable-diffusion-2"
```

#### Solution 5: Clear CUDA Cache
```bash
python -c "import torch; torch.cuda.empty_cache()"
```

#### Solution 6: Monitor VRAM Usage
```bash
# Check VRAM in real-time while app runs
# Windows: Press Ctrl+Shift+Esc, click GPU tab
# Or use NVIDIA monitoring tool
nvidia-smi -l 1  # Updates every 1 second
```

---

## 💾 Memory Optimization

### For 2GB VRAM (Very Limited)
Edit `art_generator.py`:
```python
# Around line 88-96, modify text2img_pipeline loading:
def load_text2img_pipeline():
    with st.spinner("🔄 Loading Stable Diffusion model..."):
        try:
            pipeline = StableDiffusionPipeline.from_pretrained(
                MODEL_ID,
                torch_dtype=TORCH_DTYPE,
                safety_checker=None,
            )
            pipeline.scheduler = DPMSolverMultistepScheduler.from_config(
                pipeline.scheduler.config
            )
            pipeline = pipeline.to(DEVICE)
            
            if DEVICE == "cuda":
                pipeline.enable_attention_slicing()
                pipeline.enable_sequential_cpu_offload()  # ADD THIS LINE
```

And modify defaults:
```python
# Text-to-image defaults
num_steps = st.slider(..., value=15, max_value=30, ...)      # Reduce from 50
image_height = st.selectbox(..., [256, 384], index=0, ...)   # Remove 512+
image_width = st.selectbox(..., [256, 384], index=0, ...)    # Remove 512+
```

### For 4-6GB VRAM (Moderate)
```python
# Keep image size at 384-512
# Reduce steps to 20-30
# No need for sequential_cpu_offload
```

### For 8GB+ VRAM (Good)
No changes needed, can use all default settings.

---

## 🛠️ Installation Problems

### Issue: "pip: command not found"

Python not in PATH. Fix:
1. Uninstall Python
2. Reinstall from python.org
3. **✓ CHECK: "Add Python to PATH"** (important!)
4. Restart terminal

### Issue: "No module named 'streamlit'"

Dependencies not installed. Run:
```bash
# Make sure virtual environment is activated
venv\Scripts\activate

# Then install
pip install streamlit pillow diffusers transformers accelerate safetensors
```

### Issue: "Permission denied" Error

```bash
# On Windows, try running as Administrator
# Or fix permissions:
pip install --user streamlit pillow diffusers transformers accelerate safetensors
```

### Issue: ModuleNotFoundError: No module named 'torch'

PyTorch not installed. Run:
```bash
# For GPU
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118

# For CPU (fallback)
pip install torch torchvision
```

### Issue: "Requirement already satisfied" but module still missing

Virtual environment not activated:
```bash
# Activate virtual environment first
venv\Scripts\activate

# Then run streamlit
streamlit run art_generator.py
```

---

## ⚠️ Runtime Errors

### Issue: "ConnectionError: Unable to download model"

No internet or connection timeout:
```bash
# Check internet connection
# Try again - model download takes time on first run
# If still fails, manually download:
python -c "
from diffusers import StableDiffusionPipeline
pipeline = StableDiffusionPipeline.from_pretrained('runwayml/stable-diffusion-v1-5')
# This will cache the model
"
```

### Issue: "OSError: Can't load model"

Corrupted cache:
```bash
# Clear Hugging Face cache
python -c "import shutil; shutil.rmtree('~/.cache/huggingface', ignore_errors=True)"

# On Windows using PowerShell:
Remove-Item -Recurse -Force $env:USERPROFILE\.cache\huggingface
```

### Issue: "ValueError: The model_id X does not exist"

Model path typo. Check in `art_generator.py` line ~38:
```python
MODEL_ID = "runwayml/stable-diffusion-v1-5"  # Correct

# Common typos:
# MODEL_ID = "runwayml/stable-diffusion-v1"     # Wrong
# MODEL_ID = "runway/stable-diffusion-v1-5"     # Wrong spelling
```

### Issue: "Streamlit port already in use"

Another app using port 8501:
```bash
# Use different port
streamlit run art_generator.py --server.port=8502

# Or kill process using port (Windows):
# 1. Find process: netstat -ano | findstr :8501
# 2. Kill process: taskkill /PID <PID> /F
```

### Issue: Black screen or "Empty response"

App crashed silently. Check:
1. Terminal for error messages
2. Try with `--logger.level=debug`:
   ```bash
   streamlit run art_generator.py --logger.level=debug
   ```
3. Check browser console (F12)

---

## 🚀 Performance Tuning

### Optimize for Speed (Sacrifice Quality)
```python
# In art_generator.py, modify defaults:

# Line ~244
num_steps = st.slider(
    "Inference Steps",
    min_value=5,
    max_value=30,
    value=15,  # Faster
    step=1,
)

# Line ~257
guidance_scale = st.slider(
    "Guidance Scale",
    min_value=1.0,
    max_value=15.0,
    value=5.0,  # Lower = faster but less prompt-following
    step=0.5,
)
```

### Optimize for Quality (Sacrifice Speed)
```python
# In art_generator.py, modify defaults:

# Line ~244
num_steps = st.slider(
    "Inference Steps",
    min_value=15,
    max_value=75,
    value=50,  # Better quality
    step=5,
)

# Line ~257
guidance_scale = st.slider(
    "Guidance Scale",
    min_value=3.0,
    max_value=25.0,
    value=12.0,  # Higher = more detailed
    step=0.5,
)

# Line ~267
image_height = st.selectbox(
    "Image Height",
    [512, 576, 640],  # Larger images
    index=2,  # Default to 640
)

image_width = st.selectbox(
    "Image Width",
    [512, 576, 640],  # Larger images
    index=2,  # Default to 640
)
```

### Benchmark Your System
```bash
python -c "
import torch
import time
from diffusers import StableDiffusionPipeline

device = 'cuda' if torch.cuda.is_available() else 'cpu'
print(f'Device: {device}')

pipeline = StableDiffusionPipeline.from_pretrained(
    'runwayml/stable-diffusion-v1-5',
    torch_dtype=torch.float16 if device == 'cuda' else torch.float32
)
pipeline.to(device)
pipeline.enable_attention_slicing()

start = time.time()
image = pipeline('a beautiful sunset', num_inference_steps=20).images[0]
duration = time.time() - start

print(f'Time: {duration:.1f}s')
print(f'Speed: {20/duration:.1f} steps/sec')
"
```

---

## ⚙️ Advanced Configurations

### Use Different Scheduler (Faster Generation)
Edit `art_generator.py` around line 88:
```python
# Already included by default, but other options:
from diffusers import (
    DPMSolverMultistepScheduler,  # Current (good)
    EulerAncestralDiscreteScheduler,
    PNDMScheduler,
    KDPM2AncestralDiscreteScheduler,
)

# Example: Use different scheduler
pipeline.scheduler = EulerAncestralDiscreteScheduler.from_config(
    pipeline.scheduler.config
)
```

### Enable FP32 (Better Quality but Uses More VRAM)
Edit `art_generator.py` line ~38:
```python
# Change from:
TORCH_DTYPE = torch.float16 if torch.cuda.is_available() else torch.float32

# To:
TORCH_DTYPE = torch.float32  # Better quality, uses 2x VRAM
```

### Disable Safety Checker (Already Disabled)
Already set to `safety_checker=None` for faster inference.

To enable (slower, safer):
```python
# Around line 79-82
pipeline = StableDiffusionPipeline.from_pretrained(
    MODEL_ID,
    torch_dtype=TORCH_DTYPE,
    safety_checker=None,  # Change to pipeline.safety_checker for safety check
)
```

### Custom Scheduler Settings
```python
# Advanced scheduler configuration
from diffusers import DPMSolverMultistepScheduler

scheduler_config = pipeline.scheduler.config
scheduler_config['algorithm_type'] = 'sde-dpmsolver++'
pipeline.scheduler = DPMSolverMultistepScheduler.from_config(scheduler_config)
```

### Load Model to Different Hardware
```python
# In load_text2img_pipeline() around line 95:

# Use CPU:
pipeline = pipeline.to('cpu')

# Use GPU:
pipeline = pipeline.to('cuda')

# Use specific GPU (if multiple):
pipeline = pipeline.to('cuda:0')  # First GPU
pipeline = pipeline.to('cuda:1')  # Second GPU
```

---

## 📊 System Diagnostics

### Get Complete System Info
```bash
python -c "
import torch
import platform

print('=== SYSTEM INFO ===')
print(f'OS: {platform.system()} {platform.release()}')
print(f'Python: {platform.python_version()}')

print('\n=== GPU INFO ===')
print(f'CUDA Available: {torch.cuda.is_available()}')
if torch.cuda.is_available():
    print(f'CUDA Version: {torch.version.cuda}')
    print(f'Device: {torch.cuda.get_device_name(0)}')
    print(f'VRAM Total: {torch.cuda.get_device_properties(0).total_memory / 1e9:.2f} GB')
    print(f'VRAM Free: {torch.cuda.mem_get_info()[0] / 1e9:.2f} GB')

print('\n=== PYTORCH INFO ===')
print(f'PyTorch: {torch.__version__}')
print(f'Cudnn Available: {torch.backends.cudnn.enabled}')
"
```

---

## 📞 Getting Help

If you still have issues:

1. **Check error message carefully** - Usually tells you exactly what's wrong
2. **Search online** - Most issues have solutions on Stack Overflow
3. **Check GitHub issues** - https://github.com/huggingface/diffusers/issues
4. **Review this guide** - Most common issues are covered here

---

**Remember: First run downloads the model (~4GB), which takes time. Be patient! ⏳**
