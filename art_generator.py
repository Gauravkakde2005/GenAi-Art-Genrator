"""
AI-Powered Digital Art Generator
A complete Streamlit application for generating images using Stable Diffusion
with text prompts, image-to-image generation, and advanced customization options.
"""

import streamlit as st
import torch
import numpy as np
from PIL import Image
import io
import os
from diffusers import StableDiffusionPipeline, StableDiffusionImg2ImgPipeline
from diffusers import DPMSolverMultistepScheduler
import time

# ============================================================================
# PAGE CONFIGURATION
# ============================================================================
st.set_page_config(
    page_title="AI Art Generator",
    page_icon="🎨",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better UI
st.markdown("""
    <style>
    .main {
        padding-top: 2rem;
    }
    .stTabs [data-baseweb="tab-list"] button [data-testid="stMarkdownContainer"] p {
        font-size: 1.2rem;
    }
    </style>
""", unsafe_allow_html=True)

# ============================================================================
# CONSTANTS AND CONFIGURATION
# ============================================================================
MODEL_ID = "runwayml/stable-diffusion-v1-5"  # Stable Diffusion v1.5 model
DEVICE = "cuda" if torch.cuda.is_available() else "cpu"
TORCH_DTYPE = torch.float16 if torch.cuda.is_available() else torch.float32

# Preset styles with example prompts
PRESET_STYLES = {
    "None": "",
    "Anime": ", anime style, beautiful, highly detailed, expressive",
    "Realistic": ", photorealistic, 8k, highly detailed, professional photography",
    "Oil Painting": ", oil painting style, classical, artistic, brushstrokes",
    "Digital Art": ", digital art, vibrant colors, modern style, detailed",
    "Cyberpunk": ", cyberpunk, neon lights, futuristic, dark, moody",
    "Fantasy": ", fantasy art, magical, mystical, epic, detailed",
    "Watercolor": ", watercolor painting, soft colors, artistic, dreamy",
    "Steampunk": ", steampunk, Victorian era, gears, brass, intricate",
}

# Negative prompts to improve quality
DEFAULT_NEGATIVE_PROMPT = "blurry, distorted, ugly, low quality, amateur"

# ============================================================================
# STREAMLIT SESSION STATE INITIALIZATION
# ============================================================================
@st.cache_resource
def initialize_session_state():
    """Initialize session state variables."""
    if "text2img_pipeline" not in st.session_state:
        st.session_state.text2img_pipeline = None
    if "img2img_pipeline" not in st.session_state:
        st.session_state.img2img_pipeline = None
    if "model_loaded" not in st.session_state:
        st.session_state.model_loaded = False
    if "generated_image" not in st.session_state:
        st.session_state.generated_image = None
    if "generation_history" not in st.session_state:
        st.session_state.generation_history = []

initialize_session_state()

# ============================================================================
# MODEL LOADING AND CACHING
# ============================================================================
@st.cache_resource
def load_text2img_pipeline():
    """
    Load and cache the text-to-image pipeline.
    This function is cached to avoid reloading the model on every interaction.
    """
    with st.spinner("🔄 Loading Stable Diffusion model... This may take a minute."):
        try:
            pipeline = StableDiffusionPipeline.from_pretrained(
                MODEL_ID,
                torch_dtype=TORCH_DTYPE,
                safety_checker=None,  # Disable safety checker for faster inference
            )
            # Add DPM Solver scheduler for faster generation
            pipeline.scheduler = DPMSolverMultistepScheduler.from_config(
                pipeline.scheduler.config
            )
            pipeline = pipeline.to(DEVICE)
            
            # Enable memory optimization
            if DEVICE == "cuda":
                pipeline.enable_attention_slicing()
                # Uncomment for even more memory optimization (slower but uses less VRAM)
                # pipeline.enable_sequential_cpu_offload()
            
            st.session_state.text2img_pipeline = pipeline
            st.session_state.model_loaded = True
            st.success("✅ Model loaded successfully!")
            return pipeline
        except Exception as e:
            st.error(f"❌ Error loading model: {str(e)}")
            return None

@st.cache_resource
def load_img2img_pipeline():
    """
    Load and cache the image-to-image pipeline.
    """
    with st.spinner("🔄 Loading Image-to-Image pipeline..."):
        try:
            pipeline = StableDiffusionImg2ImgPipeline.from_pretrained(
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
            
            st.session_state.img2img_pipeline = pipeline
            return pipeline
        except Exception as e:
            st.error(f"❌ Error loading Image-to-Image model: {str(e)}")
            return None

# ============================================================================
# IMAGE GENERATION FUNCTIONS
# ============================================================================
def generate_image_from_text(
    prompt,
    negative_prompt,
    num_steps,
    guidance_scale,
    image_height,
    image_width,
    seed
):
    """
    Generate an image from a text prompt.
    
    Args:
        prompt (str): Positive prompt describing the image
        negative_prompt (str): Negative prompt to avoid in the image
        num_steps (int): Number of inference steps (more = better quality but slower)
        guidance_scale (float): How strongly to follow the prompt (7.5 is typical)
        image_height (int): Height of generated image
        image_width (int): Width of generated image
        seed (int): Random seed for reproducibility
    
    Returns:
        PIL.Image: Generated image
    """
    if not prompt.strip():
        st.error("❌ Please enter a text prompt!")
        return None
    
    # Load pipeline if not already loaded
    if st.session_state.text2img_pipeline is None:
        pipeline = load_text2img_pipeline()
        if pipeline is None:
            return None
    else:
        pipeline = st.session_state.text2img_pipeline
    
    try:
        # Set seed for reproducibility
        if seed != -1:
            generator = torch.Generator(device=DEVICE).manual_seed(seed)
        else:
            generator = None
        
        # Generate image
        with st.spinner("🎨 Generating image... This may take a moment."):
            image = pipeline(
                prompt=prompt,
                negative_prompt=negative_prompt,
                num_inference_steps=num_steps,
                guidance_scale=guidance_scale,
                height=image_height,
                width=image_width,
                generator=generator,
            ).images[0]
        
        return image
    
    except Exception as e:
        st.error(f"❌ Error generating image: {str(e)}")
        return None

def generate_image_from_image(
    input_image,
    prompt,
    negative_prompt,
    num_steps,
    guidance_scale,
    strength,
    seed
):
    """
    Generate an image by modifying an input image based on a prompt.
    
    Args:
        input_image (PIL.Image): Input image to modify
        prompt (str): Positive prompt describing modifications
        negative_prompt (str): Negative prompt to avoid
        num_steps (int): Number of inference steps
        guidance_scale (float): How strongly to follow the prompt
        strength (float): 0.0 to 1.0, how much to transform the image
        seed (int): Random seed
    
    Returns:
        PIL.Image: Generated/modified image
    """
    if not prompt.strip():
        st.error("❌ Please enter a text prompt!")
        return None
    
    if input_image is None:
        st.error("❌ Please upload an image!")
        return None
    
    # Load pipeline if not already loaded
    if st.session_state.img2img_pipeline is None:
        pipeline = load_img2img_pipeline()
        if pipeline is None:
            return None
    else:
        pipeline = st.session_state.img2img_pipeline
    
    try:
        # Resize input image to appropriate size
        input_image = input_image.convert("RGB")
        input_image = input_image.resize((512, 512))
        
        if seed != -1:
            generator = torch.Generator(device=DEVICE).manual_seed(seed)
        else:
            generator = None
        
        with st.spinner("🎨 Transforming image... This may take a moment."):
            image = pipeline(
                prompt=prompt,
                image=input_image,
                negative_prompt=negative_prompt,
                num_inference_steps=num_steps,
                guidance_scale=guidance_scale,
                strength=strength,
                generator=generator,
            ).images[0]
        
        return image
    
    except Exception as e:
        st.error(f"❌ Error generating image: {str(e)}")
        return None

# ============================================================================
# UTILITY FUNCTIONS
# ============================================================================
def save_image_to_bytes(image):
    """Convert PIL image to bytes for download."""
    buffer = io.BytesIO()
    image.save(buffer, format="PNG")
    buffer.seek(0)
    return buffer.getvalue()

def get_device_info():
    """Get information about available compute device."""
    if torch.cuda.is_available():
        cuda_version = torch.version.cuda
        device_name = torch.cuda.get_device_name(0)
        return f"GPU: {device_name} (CUDA {cuda_version})"
    else:
        return "CPU: Running on CPU (slower, consider GPU for better performance)"

# ============================================================================
# MAIN APPLICATION UI
# ============================================================================
def main():
    # Header
    st.title("🎨 AI Art Generator")
    st.markdown("Generate stunning images from text using Stable Diffusion")
    
    # Display device info in sidebar
    with st.sidebar:
        st.markdown("### 📊 System Info")
        st.info(get_device_info())
        
        st.markdown("---")
        st.markdown("### ℹ️ About")
        st.markdown("""
        **AI Art Generator** uses Stable Diffusion v1.5 to create
        beautiful images from text prompts.
        
        **Features:**
        - Text-to-Image generation
        - Image-to-Image transformation
        - Preset artistic styles
        - Advanced parameter control
        - Download generated images
        - GPU acceleration support
        
        **Tips:**
        - Use detailed prompts for better results
        - Higher guidance scale = more faithful to prompt
        - More steps = better quality but slower
        - Use presets for quick style application
        """)
    
    # Create tabs for different features
    tab1, tab2, tab3 = st.tabs(["🖼️ Text-to-Image", "🎭 Image-to-Image", "⚙️ Settings"])
    
    # ========================================================================
    # TAB 1: TEXT-TO-IMAGE GENERATION
    # ========================================================================
    with tab1:
        st.header("Generate Images from Text")
        
        col1, col2 = st.columns([2, 1])
        
        with col1:
            # Prompt input
            st.markdown("### 📝 Your Prompt")
            prompt = st.text_area(
                "Enter your image description:",
                height=80,
                placeholder="e.g., A majestic eagle soaring over snow-capped mountains at sunset...",
                label_visibility="collapsed"
            )
            
            # Preset style selector
            selected_style = st.selectbox(
                "🎨 Apply a preset style:",
                list(PRESET_STYLES.keys()),
                key="style_selector"
            )
            
            if selected_style != "None":
                prompt += PRESET_STYLES[selected_style]
                st.info(f"✨ Style applied: {selected_style}")
            
            # Negative prompt
            st.markdown("### ❌ What to Avoid (Negative Prompt)")
            negative_prompt = st.text_area(
                "Enter things you don't want in the image:",
                height=60,
                value=DEFAULT_NEGATIVE_PROMPT,
                placeholder="e.g., blurry, distorted, low quality...",
                label_visibility="collapsed"
            )
        
        with col2:
            st.markdown("### 🎯 Quick Presets")
            if st.button("🎬 Cinematic"):
                st.session_state.quick_prompt = "cinematic, professional photography, 8k, highly detailed, dramatic lighting"
            if st.button("✨ Magical"):
                st.session_state.quick_prompt = "magical, ethereal, glowing, mystical, beautiful"
            if st.button("🤖 Sci-Fi"):
                st.session_state.quick_prompt = "sci-fi, futuristic, neon, cyberpunk, advanced technology"
        
        # Advanced parameters
        st.markdown("---")
        st.markdown("### ⚙️ Generation Parameters")
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            num_steps = st.slider(
                "Inference Steps",
                min_value=10,
                max_value=50,
                value=30,
                step=5,
                help="More steps = better quality but slower generation"
            )
        
        with col2:
            guidance_scale = st.slider(
                "Guidance Scale",
                min_value=1.0,
                max_value=20.0,
                value=7.5,
                step=0.5,
                help="How strongly to follow the prompt"
            )
        
        with col3:
            image_height = st.selectbox(
                "Image Height",
                [256, 384, 512, 576, 640],
                index=2,
                help="Higher = more detail but slower & more VRAM"
            )
        
        with col4:
            image_width = st.selectbox(
                "Image Width",
                [256, 384, 512, 576, 640],
                index=2,
                help="Aspect ratio: height × width"
            )
        
        # Seed for reproducibility
        col1, col2 = st.columns([3, 1])
        with col1:
            seed = st.number_input(
                "Random Seed (for reproducibility)",
                min_value=-1,
                value=-1,
                help="-1 for random seed"
            )
        with col2:
            st.markdown("#")
            use_random_seed = st.checkbox("Random", value=seed == -1)
            if use_random_seed:
                seed = -1
        
        # Generate button
        st.markdown("---")
        col1, col2, col3 = st.columns([1, 1, 2])
        
        with col1:
            generate_button = st.button(
                "🎨 Generate Image",
                use_container_width=True,
                type="primary"
            )
        
        with col2:
            if st.session_state.generated_image is not None:
                image_bytes = save_image_to_bytes(st.session_state.generated_image)
                st.download_button(
                    "📥 Download",
                    data=image_bytes,
                    file_name="generated_art.png",
                    mime="image/png",
                    use_container_width=True
                )
        
        # Generate image if button clicked
        if generate_button:
            if not prompt.strip():
                st.error("❌ Please enter a prompt!")
            else:
                generated_image = generate_image_from_text(
                    prompt=prompt,
                    negative_prompt=negative_prompt,
                    num_steps=num_steps,
                    guidance_scale=guidance_scale,
                    image_height=image_height,
                    image_width=image_width,
                    seed=seed
                )
                
                if generated_image is not None:
                    st.session_state.generated_image = generated_image
                    st.session_state.generation_history.append({
                        "prompt": prompt,
                        "image": generated_image,
                        "timestamp": time.time()
                    })
        
        # Display generated image
        st.markdown("---")
        if st.session_state.generated_image is not None:
            st.markdown("### 🖼️ Generated Image")
            st.image(st.session_state.generated_image, use_column_width=True)
            
            st.success("✅ Image generated successfully!")
            st.caption(f"Prompt: {prompt}")
        else:
            st.info("👆 Click 'Generate Image' to start creating!")
    
    # ========================================================================
    # TAB 2: IMAGE-TO-IMAGE GENERATION
    # ========================================================================
    with tab2:
        st.header("Transform Images with AI")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("### 📤 Upload Base Image")
            uploaded_image = st.file_uploader(
                "Choose an image to transform:",
                type=["jpg", "jpeg", "png"],
                label_visibility="collapsed"
            )
            
            if uploaded_image is not None:
                input_image = Image.open(uploaded_image)
                st.image(input_image, caption="Original Image", use_column_width=True)
        
        with col2:
            st.markdown("### 📝 Transform Prompt")
            img_prompt = st.text_area(
                "Describe how to transform the image:",
                height=100,
                placeholder="e.g., Turn this into an oil painting in the style of Van Gogh",
                label_visibility="collapsed"
            )
            
            img_negative_prompt = st.text_area(
                "What to avoid:",
                height=60,
                value=DEFAULT_NEGATIVE_PROMPT,
                label_visibility="collapsed"
            )
        
        # Image-to-image parameters
        st.markdown("---")
        st.markdown("### ⚙️ Parameters")
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            img_steps = st.slider(
                "Steps",
                min_value=10,
                max_value=50,
                value=20,
                step=5,
                key="img2img_steps"
            )
        
        with col2:
            img_guidance = st.slider(
                "Guidance Scale",
                min_value=1.0,
                max_value=20.0,
                value=7.5,
                step=0.5,
                key="img2img_guidance"
            )
        
        with col3:
            img_strength = st.slider(
                "Strength (0=no change, 1=full change)",
                min_value=0.1,
                max_value=1.0,
                value=0.7,
                step=0.1,
                help="How much to transform the image"
            )
        
        with col4:
            img_seed = st.number_input(
                "Seed",
                min_value=-1,
                value=-1,
                key="img2img_seed",
                help="-1 for random"
            )
        
        # Generate transformed image
        st.markdown("---")
        if st.button("🎭 Transform Image", type="primary", use_container_width=True):
            if uploaded_image is None:
                st.error("❌ Please upload an image!")
            elif not img_prompt.strip():
                st.error("❌ Please enter a transformation prompt!")
            else:
                input_image = Image.open(uploaded_image)
                transformed_image = generate_image_from_image(
                    input_image=input_image,
                    prompt=img_prompt,
                    negative_prompt=img_negative_prompt,
                    num_steps=img_steps,
                    guidance_scale=img_guidance,
                    strength=img_strength,
                    seed=img_seed
                )
                
                if transformed_image is not None:
                    st.session_state.generated_image = transformed_image
                    col1, col2 = st.columns(2)
                    with col1:
                        st.image(input_image, caption="Original Image")
                    with col2:
                        st.image(transformed_image, caption="Transformed Image")
                    
                    image_bytes = save_image_to_bytes(transformed_image)
                    st.download_button(
                        "📥 Download Transformed Image",
                        data=image_bytes,
                        file_name="transformed_art.png",
                        mime="image/png",
                        use_container_width=True
                    )
    
    # ========================================================================
    # TAB 3: SETTINGS & INFORMATION
    # ========================================================================
    with tab3:
        st.header("Settings & Information")
        
        st.markdown("### 📊 System Information")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.metric("Compute Device", "GPU" if DEVICE == "cuda" else "CPU")
            st.metric("Torch Version", torch.__version__)
        
        with col2:
            if torch.cuda.is_available():
                st.metric("CUDA Available", "Yes")
                st.metric("GPU Memory Free", f"{torch.cuda.mem_get_info()[0] / 1e9:.2f} GB")
            else:
                st.metric("CUDA Available", "No")
                st.metric("Model Type", str(TORCH_DTYPE))
        
        st.markdown("---")
        st.markdown("### 💡 Tips & Tricks")
        st.markdown("""
        **Prompt Writing Tips:**
        - Be specific and descriptive
        - Include style references (e.g., "in the style of X")
        - Add quality descriptors (e.g., "high quality", "detailed", "8k")
        - Use negative prompts to exclude unwanted elements
        
        **Parameter Tuning:**
        - **Inference Steps**: 20-30 for good balance, 50+ for high quality
        - **Guidance Scale**: 7.5 typical, higher (12-15) for more prompt fidelity
        - **Strength**: 0.5-0.75 for subtle changes, 0.75-1.0 for major changes
        
        **Performance Optimization:**
        - Use GPU for much faster generation
        - Lower image resolution for faster generation
        - Batch multiple generations to reduce overhead
        - Use presets for quick style application
        """)
        
        st.markdown("---")
        st.markdown("### 📚 Model Information")
        st.markdown(f"""
        **Model**: Stable Diffusion v1.5
        **Provider**: Hugging Face
        **Framework**: Diffusers
        **License**: Open source
        
        This model is optimized for general-purpose image generation
        and can create a wide variety of artistic styles and subjects.
        """)
        
        st.markdown("---")
        st.markdown("### 🧹 Cache Management")
        if st.button("Clear Generation History"):
            st.session_state.generation_history = []
            st.success("✅ History cleared!")
        
        if len(st.session_state.generation_history) > 0:
            st.markdown(f"**Total Generations**: {len(st.session_state.generation_history)}")

if __name__ == "__main__":
    main()
