import streamlit as st
from PIL import Image
from PIL.ExifTags import TAGS
import numpy as np
import io
import cv2

# --- Helper Functions ---

def get_metadata(image):
    """Extracts EXIF metadata from an image."""
    exif_data = {}
    try:
        info = image._getexif()
        if info:
            for tag, value in info.items():
                decoded = TAGS.get(tag, tag)
                exif_data[decoded] = str(value)
    except Exception:
        pass
    return exif_data

def get_quantization_tables(image):
    """Extracts JPEG quantization tables from an image."""
    try:
        tables = image.quantization
        return tables
    except AttributeError:
        return None

def perform_ela(image, quality=90):
    """Performs Error Level Analysis on an image."""
    temp_buffer = io.BytesIO()
    image.save(temp_buffer, format='JPEG', quality=quality)
    temp_buffer.seek(0)
    resaved_image = Image.open(temp_buffer)
    original_array = np.array(image, dtype=np.float32)
    resaved_array = np.array(resaved_image, dtype=np.float32)
    diff = np.abs(original_array - resaved_array) * 15
    ela_image = Image.fromarray(diff.clip(0, 255).astype(np.uint8))
    return ela_image

def perform_noise_analysis(image):
    """Performs a simple noise analysis by isolating the noise."""
    cv_image = np.array(image)
    cv_image_bgr = cv_image[:, :, ::-1].copy()
    denoised_image = cv2.fastNlMeansDenoisingColored(cv_image_bgr, None, 10, 10, 7, 21)
    noise = np.abs(cv_image_bgr.astype(np.float32) - denoised_image.astype(np.float32)) * 10
    noise_image = Image.fromarray(noise.clip(0, 255).astype(np.uint8))
    return noise_image

# --- Streamlit App ---

st.set_page_config(layout="wide")
st.title("🕵️‍♂️ Digital Image Forensics Tool")

uploaded_file = st.file_uploader("Upload an image to analyze...", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    st.image(uploaded_file, caption="Original Image", use_column_width=True)
    
    if st.button("Run Forensic Analysis"):
        
        original_image = Image.open(uploaded_file)
        rgb_image = original_image.convert('RGB')
        
        st.header("Analysis Results")

        col1, col2 = st.columns(2)

        with col1:
            # --- Metadata Section ---
            st.subheader("📝 Metadata (EXIF)")
            metadata = get_metadata(original_image)
            if not metadata:
                st.warning("No EXIF metadata found.")
            else:
                st.json(metadata, expanded=False)

            # --- JPEG Quantization Tables ---
            st.subheader("🔑 JPEG Quantization Tables")
            tables = get_quantization_tables(original_image)
            
            # This 'if/else' block is now correctly indented
            if tables:
                st.write("Found quantization tables. These act like a 'fingerprint' of the saving software.")
                for table_id, table_data in tables.items():
                    st.text(f"Table {table_id}:")
                    st.text(table_data)
            else:
                st.warning("No JPEG quantization tables found. The image may not be a JPEG.")

        with col2:
            # --- ELA Section ---
            st.subheader("🎨 Error Level Analysis (ELA)")
            st.info("Brighter areas in ELA suggest a different compression level, hinting at manipulation.")
            ela_result = perform_ela(rgb_image)
            st.image(ela_result, caption="ELA Result", use_column_width=True)

            # --- Noise Analysis Section ---
            st.subheader("🔊 Noise Analysis")
            st.info("Inconsistent noise patterns can indicate that parts of an image were added from different sources.")
            noise_result = perform_noise_analysis(rgb_image)
            st.image(noise_result, caption="Noise Map", use_column_width=True)
