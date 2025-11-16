# app.py

import streamlit as st
from PIL import Image
from utils import generate_image
from model import preprocess_image, run_triposr
import os

st.set_page_config(page_title="Text → Image → 3D", layout="centered")
st.title("Text → Image → 3D")

prompt = st.text_area("Enter prompt:", "A cute futuristic robot")

if st.button("Generate"):
    try:
        # --- SDXL IMAGE GENERATION ---
        st.info("Generating SDXL image...")
        img_result = generate_image(prompt)

        if isinstance(img_result, str):
            img = Image.open(img_result)
        else:
            img = img_result

        st.image(img, caption="Generated Image", width=400)

        # --- PREPROCESSING (hidden) ---
        clean_img = preprocess_image(img)

        # --- RUNNING TRIPOSR ---
        st.info("Running TripoSR...")
        mesh_path = run_triposr(clean_img, output_format="obj")

        st.success("3D model ready!")

        # --- DOWNLOAD SECTION ---
        if os.path.exists(mesh_path):
            with open(mesh_path, "rb") as f:
                st.download_button(
                    label=f"Download 3D Model ({os.path.splitext(mesh_path)[1]})",
                    data=f,
                    file_name=os.path.basename(mesh_path),
                    mime="application/octet-stream"
                )
        else:
            st.error("3D model file not found!")

    except Exception as e:
        st.error(f"Error: {e}")
