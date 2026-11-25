# 🧠 EmotiVision AI — Facial Expression Recognition Studio

**An interactive facial expression recognition platform powered by Deep Learning, Computer Vision and Artificial Intelligence.**

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![TensorFlow](https://img.shields.io/badge/TensorFlow-FF6F00?style=for-the-badge&logo=tensorflow&logoColor=white)
![Keras](https://img.shields.io/badge/Keras-D00000?style=for-the-badge&logo=keras&logoColor=white)
![OpenCV](https://img.shields.io/badge/OpenCV-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-000000?style=for-the-badge&logo=flask&logoColor=white)
![Git LFS](https://img.shields.io/badge/Git_LFS-Enabled-F05032?style=for-the-badge&logo=git&logoColor=white)
![Status](https://img.shields.io/badge/Status-Completed-22C55E?style=for-the-badge)

---

## 🌐 Project Overview

EmotiVision AI is a computer vision application designed to classify facial expressions using a trained Convolutional Neural Network (CNN).

The project combines deep learning, image processing and an interactive web interface to demonstrate real-time facial expression classification.

The repository includes the trained model, experimental notebook, Python backend, frontend interface and application dependencies.

## 📊 Project at a Glance

| Component | Description |
|---|---|
| Project Status | Completed |
| Research Domain | Computer Vision |
| Core Task | Facial Expression Classification |
| Architecture | Convolutional Neural Network |
| Deep Learning Framework | TensorFlow / Keras |
| Image Processing | OpenCV |
| Backend | Flask |
| Inference Mode | Real-time webcam |
| Model Format | Keras |
| Model Distribution | Git LFS |
| Application Availability | Local execution |

## 🎯 Project Objectives

- Develop a deep learning model for facial expression classification.
- Apply computer vision techniques to facial image processing.
- Explore real-time neural network inference.
- Integrate a trained CNN into a functional web application.
- Provide an interactive environment for exploring model predictions.
- Preserve the experimental notebook and trained model for research and educational purposes.

## ✨ Key Features

| Feature | Description |
|---|---|
| Facial Expression Recognition | CNN-based expression classification |
| Live Webcam Inference | Real-time processing of camera input |
| Interactive Dashboard | Visualization of model predictions |
| Deep Learning Integration | Trained TensorFlow/Keras model |
| Camera Controls | Start and stop webcam processing |
| Web Interface | English-language interactive interface |
| Experimental Notebook | Original model development workflow |
| Local Execution | Run the application on a personal computer |

## 🧠 Deep Learning Architecture

The application uses a Convolutional Neural Network to learn visual patterns associated with facial expression categories.

The general classification pipeline includes:

- Facial image preprocessing.
- Convolutional feature extraction.
- Non-linear activation functions.
- Spatial feature reduction.
- Neural classification.
- Expression-class prediction.

The original experimental notebook contains the model implementation and training workflow.

## 📚 Dataset — FER2013

The model was developed for facial expression classification using the Facial Expression Recognition 2013 dataset.

FER2013 contains grayscale facial images with a resolution of 48 × 48 pixels, organized into seven expression categories.

| Expression Class |
|---|
| Angry |
| Disgust |
| Fear |
| Happy |
| Sad |
| Surprise |
| Neutral |

These categories represent dataset annotations and predicted facial expressions, not verified internal emotional states.

## ⚙️ System Architecture

```mermaid
flowchart TD
    A[Webcam Input] --> B[Image Acquisition]
    B --> C[Facial Image Processing]
    C --> D[Image Preprocessing]
    D --> E[Trained CNN Model]
    E --> F[Expression Classification]
    F --> G[Flask Backend]
    G --> H[Interactive Web Interface]
    H --> I[Prediction Visualization]
```

## 🔬 Experimental Workflow

The original Jupyter notebook provides the experimental foundation of the project.

The research workflow covers:

- Dataset preparation.
- Image preprocessing.
- CNN architecture development.
- Model training.
- Model evaluation.
- Trained model serialization.
- Integration into the inference application.

The experimental notebook is available in:

`TP_final.ipynb`

## 🛠️ Technology Stack

| Layer | Technologies |
|---|---|
| Programming | Python, JavaScript |
| Deep Learning | TensorFlow, Keras |
| Neural Architecture | CNN |
| Computer Vision | OpenCV |
| Backend | Flask |
| Frontend | HTML5, CSS3, JavaScript |
| Experimentation | Jupyter Notebook |
| Dependency Management | pip |
| Version Control | Git, GitHub |
| Large File Management | Git LFS |

## 📂 Project Structure

```text
emotivision-ai/
│
├── templates/
│   └── index.html
│
├── app.py
├── best_model_stable.keras
├── TP_final.ipynb
├── requirements.txt
├── .gitattributes
├── .gitignore
└── README.md
```

| File | Description |
|---|---|
| app.py | Flask application and inference backend |
| templates/index.html | Interactive frontend |
| best_model_stable.keras | Trained deep learning model |
| TP_final.ipynb | Experimental Jupyter notebook |
| requirements.txt | Python application dependencies |
| .gitattributes | Git LFS configuration |
| .gitignore | Git exclusion rules |
| README.md | Project documentation |

## 📦 Trained Model Availability

The trained model is included in the repository.

- Model file: `best_model_stable.keras`
- Model format: Keras
- Model size: Approximately 56 MB
- Distribution: Git Large File Storage (Git LFS)

Git LFS allows the trained model to be distributed alongside the application source code.

## 🚀 Installation and Getting Started

### Prerequisites

- Python
- Git
- Git LFS
- A webcam for live inference
- A compatible web browser

### 1. Configure Git LFS

```bash
git lfs install
```

### 2. Clone the Repository

```bash
git clone https://github.com/ABDELARAHMENE-TABOUCHI/emotivision-ai.git
cd emotivision-ai
git lfs pull
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate the environment on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

On Linux or macOS:

```bash
source .venv/bin/activate
```

### 4. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Launch the Application

```bash
python app.py
```

### 6. Open EmotiVision AI

Open the following address in Chrome or Microsoft Edge:

http://127.0.0.1:5000

Allow camera access when using live mode.

Use the Stop control to release the camera after completing the session.

## 🔁 Research Reproducibility

The repository provides:

- Original experimental notebook.
- Trained CNN model.
- Application source code.
- Frontend implementation.
- Dependency configuration.
- Local execution instructions.

Exact reproduction of training results may depend on dataset availability, software versions, hardware and training configurations.

## ✅ Project Completion

- [x] Facial expression dataset preparation.
- [x] CNN model development.
- [x] Deep learning model training.
- [x] Model evaluation.
- [x] Trained model serialization.
- [x] Flask backend integration.
- [x] Real-time webcam inference.
- [x] Interactive web interface.
- [x] Dependency configuration.
- [x] Trained model publication using Git LFS.
- [x] GitHub repository publication.

## 🔮 Future Perspectives

The core project is completed. Potential extensions include:

- Public cloud deployment.
- Lightweight model optimization.
- ONNX model conversion.
- Browser-based inference.
- Expanded evaluation across diverse datasets.
- Improved robustness under different lighting conditions.
- Additional model benchmarking.

## ⚠️ Research and Ethical Disclaimer

EmotiVision AI is an educational and research-oriented project.

The application predicts facial expression categories based on visual patterns. It does not determine a person's actual emotions, intentions, personality or psychological condition.

Predictions may be affected by lighting, camera quality, dataset bias and individual differences.

The application must not be used for medical diagnosis, surveillance, recruitment decisions or psychological assessment.

Camera-based analysis should only be performed with informed consent.

## 👨‍💻 Author

**Abdelrahmene Tabouchi**

AI & Data Science Engineering Student

Badji Mokhtar University — Annaba, Algeria

[GitHub Profile](https://github.com/ABDELARAHMENE-TABOUCHI)

---

<div align="center">

### 🧠 EmotiVision AI

**From Facial Expressions to Visual Intelligence.**

Artificial Intelligence · Deep Learning · Computer Vision · Research

⭐ If you find this project interesting, consider starring the repository.

</div>