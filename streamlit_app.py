# streamlit_app/superres_app.py
import streamlit as st
import cv2
import os
import numpy as np
from PIL import Image
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from utils.user_utils import load_superres_model, upscale_image
from utils.visualizer import crop_center

st.set_page_config(page_title="Super Resolution App", layout="wide")
st.title("🔍 AI Image Super-Resolution")

model = st.sidebar.selectbox("Select Model", ["edsr", "espcn", "fsrcnn", "lapsrn"])
scale = st.sidebar.radio("Upscaling Factor", [2, 3, 4])
crop = st.sidebar.checkbox("Crop Center (for better comparison)", value=False)

uploaded = st.file_uploader("Upload a low-resolution image", type=["png", "jpg", "jpeg"])
if uploaded:
    image = Image.open(uploaded)
    img_np = np.array(image.convert("RGB"))[:, :, ::-1]  # PIL to BGR
    st.image(image, caption="Original Image", use_container_width=True)

    # Upscale
    sr_model = load_superres_model(model, scale)
    output = upscale_image(sr_model, img_np)
    bicubic = cv2.resize(img_np, (output.shape[1], output.shape[0]), interpolation=cv2.INTER_CUBIC)

    # Show results
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("🔎 Bicubic Upscale")
        st.image(crop_center(bicubic) if crop else bicubic, channels="BGR")
    with col2:
        st.subheader(f"✨ {model.upper()}_x{scale}")
        st.image(crop_center(output) if crop else output, channels="BGR")
