<div align="center">

# 🚀 Iris ML Operations Cockpit

### *A Transparent, End-to-End Machine Learning Pipeline Manager*

<br>

![Python](https://img.shields.io/badge/Python-3.8+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-Ready-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-UI-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![scikit-learn](https://img.shields.io/badge/Scikit--Learn-ML-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-API-000000?style=for-the-badge&logo=flask&logoColor=white)

<br>

**🔍 See Everything · 🎯 Control Everything · 🧠 Learn Everything**

<br>

[Getting Started](#-getting-started) · [Features](#-features) · [Architecture](#-architecture) · [Usage Guide](#-usage-guide)

---

</div>

<br>

## 💡 What Is This?

> **No more black boxes.** The Iris ML Operations Cockpit opens up your entire ML pipeline so you can see exactly what's happening at every stage.

Think of it as **mission control for your ML workflow**—with glass walls. Train models, package containers, deploy APIs, and stress-test everything, all from a single beautiful dashboard.

<br>

## 🎯 Why Does This Exist?

<table>
<tr>
<td width="50%" valign="top">

### 🛠️ It's a Real Tool
A fully functional admin interface for deploying an Iris Classification model. Click buttons, ship models.

</td>
<td width="50%" valign="top">

### 📚 It's a Learning Platform
Every operation includes educational overlays showing the *why* and *how*—not just the *what*.

</td>
</tr>
</table>

<br>

## ✨ Features

<table>
<tr>
<td align="center" width="25%">
<br>
<img src="https://img.icons8.com/fluency/96/workflow.png" width="60"/>
<br><br>
<b>Visual Pipeline</b>
<br>
<sub>4-stage interface covering Data Science, Engineering, DevOps & QA</sub>
<br><br>
</td>
<td align="center" width="25%">
<br>
<img src="https://img.icons8.com/fluency/96/play.png" width="60"/>
<br><br>
<b>One-Click Training</b>
<br>
<sub>Automated model training and serialization</sub>
<br><br>
</td>
<td align="center" width="25%">
<br>
<img src="https://img.icons8.com/fluency/96/versions.png" width="60"/>
<br><br>
<b>Semantic Versioning</b>
<br>
<sub>Built-in Patch/Minor/Major version control</sub>
<br><br>
</td>
<td align="center" width="25%">
<br>
<img src="https://img.icons8.com/fluency/96/docker.png" width="60"/>
<br><br>
<b>Docker Integration</b>
<br>
<sub>Build & deploy containers from the UI</sub>
<br><br>
</td>
</tr>
<tr>
<td align="center" width="25%">
<br>
<img src="https://img.icons8.com/fluency/96/test-passed.png" width="60"/>
<br><br>
<b>Live QA Testing</b>
<br>
<sub>Unit tests & stress tests built right in</sub>
<br><br>
</td>
<td align="center" width="25%">
<br>
<img src="https://img.icons8.com/fluency/96/visible.png" width="60"/>
<br><br>
<b>Glass-Box Panels</b>
<br>
<sub>See the code behind every operation</sub>
<br><br>
</td>
<td align="center" width="25%">
<br>
<img src="https://img.icons8.com/fluency/96/api.png" width="60"/>
<br><br>
<b>REST API</b>
<br>
<sub>Instant /predict endpoint deployment</sub>
<br><br>
</td>
<td align="center" width="25%">
<br>
<img src="https://img.icons8.com/fluency/96/dashboard.png" width="60"/>
<br><br>
<b>Real-Time Feedback</b>
<br>
<sub>Live stdout/stderr in the UI</sub>
<br><br>
</td>
</tr>
</table>

<br>

## 🏗️ Architecture

```
                          ┌─────────────────────────────────┐
                          │     🖥️  STREAMLIT DASHBOARD     │
                          │         (User Interface)        │
                          └───────────────┬─────────────────┘
                                          │
                                          ▼
                          ┌─────────────────────────────────┐
                          │   ⚙️  COMMAND LAYER (Subprocess) │
                          └───────────────┬─────────────────┘
                                          │
              ┌───────────────────────────┼───────────────────────────┐
              │                           │                           │
              ▼                           ▼                           ▼
┌─────────────────────────┐ ┌─────────────────────────┐ ┌─────────────────────────┐
│   🧪 TRAINING SCRIPT    │ │    🐳 DOCKER DAEMON     │ │   🌐 FLASK CONTAINER    │
│    (Scikit-Learn)       │ │    (Image Builder)      │ │     (REST API)          │
│                         │ │                         │ │                         │
│    Generates .pkl  ────►│ │◄──── Updates Registry   │ │    Exposes :80/predict  │
└─────────────────────────┘ └─────────────────────────┘ └────────────┬────────────┘
                                                                     │
                                                                     ▼
                                                        ┌─────────────────────────┐
                                                        │   🧪 QA & STRESS TESTS  │
                                                        │   (Load Testing Suite)  │
                                                        └─────────────────────────┘
```

<br>

## 🔬 Model Specifications

<div align="center">

| | |
|:---:|:---|
| 🧮 **Algorithm** | Logistic Regression |
| 📊 **Dataset** | Iris (150 samples, 3 classes) |
| 📥 **Inputs** | Sepal Length, Sepal Width, Petal Length, Petal Width |
| 📤 **Outputs** | `0` Setosa · `1` Versicolor · `2` Virginica |

</div>

<br>

## 🛠️ Tech Stack

<div align="center">

| Layer | Technology | Purpose |
|:-----:|:----------:|:--------|
| 🎨 | **Streamlit** | Interactive dashboard UI |
| ⚡ | **Flask** | Lightweight REST API |
| 🐳 | **Docker** | Container orchestration |
| 🤖 | **Scikit-Learn** | Model training & inference |
| 💾 | **Joblib** | Model serialization |
| 🌐 | **Requests** | HTTP testing utilities |

</div>

<br>

## 📋 Requirements

<div align="center">

| Requirement | Details |
|:-----------:|:--------|
| 💻 **OS** | Windows 10/11 (WSL2) · macOS · Linux |
| 🐳 **Docker** | Docker Desktop (running) |
| 🐍 **Python** | Version 3.8+ |
| 💿 **Storage** | ~1GB per image build |

</div>

<br>

## 🚀 Getting Started

### 1️⃣ Install Dependencies

```bash
pip install streamlit pandas scikit-learn joblib flask requests
```

### 2️⃣ Verify Docker

```bash
docker ps
```
> ✅ If this runs without errors, you're ready!

### 3️⃣ Launch the Cockpit

```bash
streamlit run app.py
```

> 🌐 Opens automatically at `http://localhost:8501`

<br>

## 📖 Usage Guide

<table>
<tr>
<td width="25%" align="center">

### 1️⃣
## 🔬
**Data Science**

Click *"Run train_model.py"*

Generate your model artifact

</td>
<td width="25%" align="center">

### 2️⃣
## ⚙️
**Engineering**

Select version type

Click *"Build Image"*

</td>
<td width="25%" align="center">

### 3️⃣
## 🚢
**DevOps**

Click *"Start Container"*

Test with *"Send Payload"*

</td>
<td width="25%" align="center">

### 4️⃣
## ✅
**QA**

Run *"Unit Tests"*

Run *"Stress Test"*

</td>
</tr>
</table>

<br>

## ⚠️ Important Notes

> [!NOTE]
> **Single Container Instance** — The dashboard manages one container (`iris_container`). Starting a new one stops the previous.

> [!NOTE]
> **Local Storage Only** — Images stay on your machine. For production, push to Docker Hub or AWS ECR.

> [!CAUTION]
> **Port 80 Required** — The app uses Port 80 by default. Ensure nothing else is using it.

<br>

## ⚡ Quick Reference

```
📁 Project Structure
│
├── 📄 app.py              # Streamlit dashboard
├── 📄 train_model.py      # Model training script
├── 📄 Dockerfile          # Container definition
├── 📄 requirements.txt    # Python dependencies
└── 📦 model.pkl           # Serialized model (generated)
```

<br>

## 📜 Disclaimer

> **🔒 For Development & Learning**
> 
> This tool provides root-level access to Docker commands on your machine. Make sure you trust the code before running in an administrative environment.

<br>

---

<div align="center">

### Made with ❤️ for ML Engineers Who Like to See What's Happening

<br>

⭐ **Star this repo if you found it useful!** ⭐

<br>

</div>
