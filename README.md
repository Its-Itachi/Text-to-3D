# 🧊 AI-Powered Text-to-3D Model Generation

A GenAI-powered web application that converts **natural language text prompts into 3D models** using a multi-stage AI pipeline. The application leverages **text-to-image generation** followed by **image-to-3D reconstruction**, delivered through an interactive web interface.

---

## 📊 Model Overview

- **Pipeline**:
  - Text → Image (SDXL)
  - Image → 3D Mesh (TripoSR)
- **Input**: Natural language text prompt  
- **Output**: 3D model (`.obj`, `.glb`, etc.)

---

## 🔍 Core Components

- **Text-to-Image**: SDXL (via Cloudflare Workers AI)
- **Image-to-3D**: TripoSR (single-image 3D reconstruction)
- **Interface**: Streamlit Web Application
  
---

## ⚙️ Enhancements

- Automatic preprocessing of generated images  
- Temporary file management for intermediate outputs  
- Support for multiple 3D file formats  
- Modular pipeline for easy extension  
- Streamlit-controlled execution flow  
- GPU-accelerated inference support (recommended)

---

## 🛠 Tech Stack

| Layer        | Tools Used |
|--------------|------------|
| UI / App     | Streamlit |
| AI Models    | SDXL, TripoSR |
| ML / Utils   | PyTorch, NumPy, Pillow |
| External API | Cloudflare Workers AI |
| Deployment   | Local (Cloud optional) |

---

## 🚀 How to Run Locally

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/Its-Itachi/Text-to-3D.git
cd Text-to-3D
````

### 2️⃣ Create a Virtual Environment

```bash
python -m venv venv
```

### 3️⃣ Activate the Virtual Environment

**Windows (PowerShell):**

```bash
venv\Scripts\Activate.ps1
```

Or:

```bash
venv\Scripts\activate
```

**macOS / Linux:**

```bash
source venv/bin/activate
```

### 4️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 5️⃣ Configure Environment Variables (Cloudflare SDXL)

Using environment variables:

```bash
CF_ACCOUNT_ID=your_account_id
CF_API_TOKEN=your_api_token
```

Or via Streamlit secrets:

```text
.streamlit/secrets.toml
```

### 6️⃣ Run the Streamlit App

```bash
streamlit run app.py
```

### 7️⃣ Open Your Browser

```text
http://localhost:8501
```

---

## 📦 Output Structure

```text
output/
 └── run_id/
     ├── input.png
     └── mesh.obj
```

Temporary files are stored in:

```text
temp/
```

---

## 👤 Author

**Name**: Jayesh Dethe

**GitHub**: [@Its-Itachi](https://github.com/Its-Itachi)

---

## ⭐ Support

If you find this project useful, please:

* ⭐ Star the repository on GitHub
* 📢 Share with friends and peers
* 🔔 Follow for more AI + 3D projects

---

## 📝 Notes

* GPU is strongly recommended for faster 3D reconstruction.
* Output quality depends heavily on the generated image.
* Complex prompts may produce noisy meshes.

---

Happy building in 3D! 🚀
