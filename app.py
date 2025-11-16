# app.py

import streamlit as st
from PIL import Image
from utils import generate_image  # your text→image generator
from model import preprocess_image, run_triposr
import os

st.set_page_config(page_title="Text → Image → 3D", layout="centered")
st.title("Text → Image → 3D (Local TripoSR)")

prompt = st.text_area("Enter prompt:", "A cute futuristic robot")

if st.button("Generate"):
    try:
        st.info("Generating SDXL image...")
        img_result = generate_image(prompt)

        if isinstance(img_result, str):
            img = Image.open(img_result)
        else:
            img = img_result

        st.image(img, caption="Generated SDXL Image", width=400)

        st.info("Preprocessing image for TripoSR...")
        clean_img = preprocess_image(img)
        st.image(clean_img, caption="Preprocessed Image", width=400)

        st.info("Running local TripoSR...")
        # You can change 'obj' to 'ply' or 'glb' if needed
        mesh_path = run_triposr(clean_img, output_format="obj")

        st.success("3D model ready!")

        if os.path.exists(mesh_path):
            st.info(f"Model saved at: {mesh_path}")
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
