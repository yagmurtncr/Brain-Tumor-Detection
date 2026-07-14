# 🧠 Brain Tumor Detection

<p>
  <img src="https://img.shields.io/badge/Python-3.8%2B-3776AB?logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/Roboflow-6706CE?logo=roboflow&logoColor=white" />
  <img src="https://img.shields.io/badge/supervision-CV-blue" />
  <img src="https://img.shields.io/badge/License-MIT-green.svg" />
</p>

Brain tumor detection on MRI images using a **Roboflow-hosted object-detection model**.
The scripts run inference on a sample MRI, save the annotated result, and count the number
of detected tumor regions with [`supervision`](https://github.com/roboflow/supervision).

> ⚕️ **Disclaimer:** This is a learning/research project and **not** a medical device. It must
> not be used for clinical diagnosis.

---

## 🏗️ How It Works

```mermaid
flowchart LR
    IMG["🧠 MRI image (b.jpg)"] --> API["Roboflow hosted model<br/>(confidence 40 · overlap 30)"]
    API --> JSON["Detection JSON"]
    JSON --> SAVE["main.py → annotated image (bb.jpg)"]
    JSON --> SV["supervision.Detections"]
    SV --> CNT["count.py → number of tumor regions"]
```

---

## 📁 Project Structure

```text
Brain-Tumor-Detection/
├── main.py        # Runs detection on a sample image, prints JSON + saves annotated output
├── count.py       # Runs detection and counts tumor regions using supervision
├── b.jpg …        # Sample MRI images
└── bb.jpg         # Example annotated output
```

---

## 🔑 API Key (Required)

The scripts use a Roboflow-hosted model, so you need a free [Roboflow](https://roboflow.com) API
key. **The key is read from an environment variable — never hardcode it in the source.**

```bash
# Linux / macOS
export ROBOFLOW_API_KEY="your_roboflow_api_key"

# Windows PowerShell
$env:ROBOFLOW_API_KEY="your_roboflow_api_key"
```

---

## 🚀 Setup & Usage

```bash
git clone https://github.com/yagmurtncr/Brain-Tumor-Detection.git
cd Brain-Tumor-Detection/Brain-Tumor-Detection
pip install -r ../requirements.txt

# Set your API key (see above), then:
python main.py     # detect + save annotated image (bb.jpg)
python count.py    # detect + print number of tumor regions
```

The scripts load `b.jpg` by relative path, so run them from inside the
`Brain-Tumor-Detection/` folder (or change the image path in the code).

---

## 🛠️ Tech Stack

- **Python**
- **Roboflow** — hosted object-detection model & inference API
- **supervision** — detection parsing and counting
