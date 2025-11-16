import os
import requests
from dotenv import load_dotenv

# Load .env
load_dotenv()

API_TOKEN = os.getenv("CLOUDFLARE_API_TOKEN")
ACCOUNT_ID = os.getenv("CLOUDFLARE_ACCOUNT_ID")

# Cloudflare SDXL model endpoint
MODEL_ENDPOINT = f"https://api.cloudflare.com/client/v4/accounts/{ACCOUNT_ID}/ai/run/@cf/stabilityai/stable-diffusion-xl-base-1.0"

def generate_image(prompt, output_path="generated.png"):
    headers = {
        "Authorization": f"Bearer {API_TOKEN}",
        "Content-Type": "application/json"
    }

    payload = {"prompt": prompt}

    response = requests.post(MODEL_ENDPOINT, headers=headers, json=payload)

    # Check status
    if response.status_code != 200:
        raise Exception(f"Request failed with status {response.status_code}:\n{response.text}")

    # Save raw bytes directly — it's already a PNG
    with open(output_path, "wb") as f:
        f.write(response.content)

    return output_path

if __name__ == "__main__":
    test_prompt = "A cute futuristic robot in a cyberpunk city"
    img_file = generate_image(test_prompt)
    print("Image saved at:", img_file)
