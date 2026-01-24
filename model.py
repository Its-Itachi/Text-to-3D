# model.py

import os
import sys
import tempfile
from PIL import Image
import subprocess

def preprocess_image(img: Image.Image) -> Image.Image:
  
    if img.mode != "RGB":
        img = img.convert("RGB")
    return img

def run_triposr(img: Image.Image, output_format: str = "obj") -> str:
   
    tmp_dir = tempfile.mkdtemp()
    input_path = os.path.join(tmp_dir, "input.png")
    img.save(input_path)

    triposr_run_path = os.path.join(os.path.dirname(__file__), "TripoSR", "run.py")
    if not os.path.exists(triposr_run_path):
        raise FileNotFoundError(f"TripoSR run.py not found at {triposr_run_path}")

    python_exe = sys.executable
    cmd = [
        python_exe, triposr_run_path,
        input_path,
        "--output-dir", tmp_dir,
        "--model-save-format", output_format
    ]

    try:
        subprocess.run(cmd, check=True)
    except subprocess.CalledProcessError as e:
        raise RuntimeError(f"TripoSR subprocess failed: {e}")

    # Recursively search tmp_dir for output file
    for root, _, files in os.walk(tmp_dir):
        for f in files:
            if f.lower().endswith(f".{output_format.lower()}"):
                return os.path.join(root, f)

    # Debug: list all files found
    all_files = [os.path.join(root, f) for root, _, files in os.walk(tmp_dir) for f in files]
    raise FileNotFoundError(
        f"TripoSR did not produce a {output_format} file. Files generated: {all_files}"
    )
