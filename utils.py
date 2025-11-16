import os
import requests
import base64
from pathlib import Path
import streamlit as st

# Load Cloudflare keys: first from Streamlit secrets, then fallback to environment
ACCOUNT_ID = st.secrets["cloudflare"]["ACCOUNT_ID"] if "cloudflare" in st.secrets else os.getenv("CF_ACCOUNT_ID")
API_TOKEN = st.secrets["cloudflare"]["API_TOKEN"] if "cloudflare" in st.secrets else os.getenv("CF_API_TOKEN")

if not ACCOUNT_ID or not API_TOKEN:
    raise RuntimeError(
        "Cloudflare API keys missing. Add them to .streamlit/secrets.toml or environment variables."
    )

# Cloudflare SDXL model endpoint
MODEL_ENDPOINT = f"https://api.cloudflare.com/client/v4/accounts/{ACCOUNT_ID}/ai/run/@cf/stabilityai/stable-diffusion-xl-base-1.0"


def generate_image(prompt: str, output_path: str = "sdxl.png") -> str:
    """
    Generate an image from a text prompt using Cloudflare SDXL and save as PNG.
    Handles both JSON (base64) or raw PNG bytes responses.

    Args:
        prompt (str): Text prompt for image generation.
        output_path (str): Path to save PNG.

    Returns:
        str: Path to saved image.
    """
    headers = {
        "Authorization": f"Bearer {API_TOKEN}",
        "Content-Type": "application/json"
    }

    payload = {"prompt": prompt}

    response = requests.post(MODEL_ENDPOINT, headers=headers, json=payload)
    if response.status_code != 200:
        raise RuntimeError(f"Request failed {response.status_code}:\n{response.text}")

    # Try JSON with base64 first
    try:
        data = response.json()
        if "result" in data and "image" in data["result"]:
            b64_image = data["result"]["image"]
            Path(output_path).write_bytes(base64.b64decode(b64_image))
        else:
            # Fallback: save raw bytes
            Path(output_path).write_bytes(response.content)
    except Exception:
        # If JSON fails entirely, save raw bytes
        Path(output_path).write_bytes(response.content)

    return output_path
