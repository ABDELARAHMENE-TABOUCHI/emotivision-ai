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

EmotiVision AI is an interactive computer vision application designed to classify facial expressions using a trained Convolutional Neural Network (CNN).

The project combines deep learning, image processing, real-time inference and an interactive web interface to bridge artificial intelligence research and practical software engineering.

Users can analyze imported images or use their webcam to explore facial expression predictions, model scores, inference latency and interactive session analytics.

The repository includes the trained model, experimental notebook, Python backend, frontend interface, application screenshots and dependencies.

## 📊 Project at a Glance

| Component | Description |
|---|---|
| Project Status | Completed |
| Research Domain | Artificial Intelligence & Computer Vision |
| Core Task | Facial Expression Classification |
| Architecture | Convolutional Neural Network |
| Training Dataset | FER2013 |
| Dataset Size | 35,887 images |
| Input Resolution | 48 × 48 pixels |
| Expression Classes | 7 |
| Deep Learning Framework | TensorFlow / Keras |
| Image Processing | OpenCV |
| Backend | Flask |
| Inference Modes | Live Webcam & Image Analysis |
| Model Format | Keras |
| Model Size | Approximately 56 MB |
| Model Distribution | Git LFS |
| Application Availability | Local execution |

## 🎯 Project Objectives

- Develop a deep learning model for facial expression classification.
- Apply computer vision techniques to facial image processing.
- Explore real-time neural network inference.
- Integrate a trained CNN into a functional web application.
- Provide an interactive environment for exploring model predictions.
- Visualize classification scores and prediction distributions.
- Monitor inference latency and session statistics.
- Preserve the experimental notebook and trained model for research and educational purposes.

## ✨ Key Features

| Feature | Description |
|---|---|
| Facial Expression Recognition | CNN-based expression classification |
| Live Webcam Inference | Real-time processing of camera input |
| Image Analysis | Classification of imported facial images |
| Face Detection | Automatic facial region detection |
| Model Scores | Score distribution across seven expression categories |
| Interactive Dashboard | Dynamic visualization of model predictions |
| Live Score Trends | Interactive prediction score curves |
| Session Analytics | Class distributions and average inference latency |
| Prediction Timeline | Chronological history of model predictions |
| CSV Export | Export numerical session results |
| Camera Controls | Start, stop and pause camera processing |
| Fullscreen Mode | Expanded analysis workspace |
| Deep Learning Integration | Trained TensorFlow/Keras model |
| Experimental Notebook | Original model development workflow |
| Local Execution | Run the application on a personal computer |

---

## 📸 Application Preview

### Facial Expression Classification

EmotiVision AI provides an interactive workspace for analyzing facial images, detecting faces and visualizing model predictions across seven expression categories.

### 😊 Happy Expression

**Predicted class:** Happy  
**Model score:** 99.7%  
**Inference latency:** 159 ms

![Happy Expression](screenshots/happy.png)

### 😐 Neutral Expression

**Predicted class:** Neutral  
**Model score:** 92.8%  
**Inference latency:** 143 ms

![Neutral Expression](screenshots/neutral.png)

### 😲 Surprise Expression

**Predicted class:** Surprise  
**Model score:** 96.4%  
**Inference latency:** 166 ms

![Surprise Expression](screenshots/surprise.png)

### 📊 Interactive Analytics Dashboard

The analytics dashboard provides an overview of model behavior during an analysis session.

Its main components include:

- Live prediction score trends.
- Expression-class distributions.
- Number of analyzed samples.
- Average inference latency.
- Prediction timeline.
- CSV export.
- Dataset and inference engine information.

![Analytics Dashboard](screenshots/analytics.png)

### 🎥 Live Camera Workspace

The live camera workspace enables real-time facial expression classification through an interactive webcam interface.

Users can start, pause and stop camera processing while exploring model predictions and inference statistics.

![Live Camera Workspace](screenshots/live-camera.png)

### Demonstration Results

| Example | Predicted Class | Model Score |
|---|---|---:|
| Example 01 | Neutral | 92.8% |
| Example 02 | Happy | 99.7% |
| Example 03 | Surprise | 96.4% |

These results illustrate individual predictions generated by the application. They do not represent the overall accuracy or generalization performance of the trained model.

### Image Credits

All demonstration portraits are AI-generated synthetic images used exclusively for testing and illustrating the facial expression classification system.

The application screenshots display actual model outputs obtained during local execution.

---

## 🧠 Deep Learning Architecture

The application uses a Convolutional Neural Network (CNN) to learn visual patterns associated with facial expression categories.

The general classification pipeline includes:

- Facial image acquisition.
- Face detection and extraction.
- Grayscale image preprocessing.
- Image resizing to 48 × 48 pixels.
- Convolutional feature extraction.
- Non-linear activation functions.
- Spatial feature reduction.
- Neural classification.
- Expression-class prediction.

The original experimental notebook contains the model implementation, training workflow and evaluation process.

## 📚 Dataset — FER2013

The model was developed for facial expression classification using the Facial Expression Recognition 2013 (FER2013) dataset.

FER2013 contains 35,887 grayscale facial images with a resolution of 48 × 48 pixels, organized into seven expression categories.

| Dataset Property | Description |
|---|---|
| Dataset | FER2013 |
| Total Images | 35,887 |
| Image Resolution | 48 × 48 pixels |
| Image Format | Grayscale |
| Number of Classes | 7 |
| Task | Multi-class image classification |

### Expression Categories

| Class ID | Expression Class |
|---|---|
| 0 | Angry |
| 1 | Disgust |
| 2 | Fear |
| 3 | Happy |
| 4 | Sad |
| 5 | Surprise |
| 6 | Neutral |

These categories represent dataset annotations and predicted facial expressions, not verified internal emotional states.

## ⚙️ System Architecture

```mermaid
flowchart TD
    A[Input Source] --> B[Live Webcam]
    A --> C[Imported Image]

    B --> D[Image Acquisition]
    C --> D

    D --> E[OpenCV Face Detection]
    E --> F[Facial Image Extraction]
    F --> G[Grayscale Preprocessing]
    G --> H[48 x 48 Model Input]

    H --> I[Trained CNN Model]
    I --> J[Seven-Class Prediction]

    J --> K[Flask Backend]
    K --> L[Interactive Web Interface]

    L --> M[Expression Classification]
    L --> N[Model Score Distribution]
    L --> O[Session Analytics]
    L --> P[Prediction Timeline]

    O --> Q[CSV Export]
    P --> Q
```

## 🔬 Experimental Workflow

The original Jupyter notebook provides the experimental foundation of the project.

The research workflow covers:

1. Dataset preparation.
2. Image preprocessing.
3. CNN architecture development.
4. Deep learning model training.
5. Model evaluation.
6. Trained model serialization.
7. Backend integration.
8. Interactive frontend development.
9. Local inference testing.
10. Application visualization and documentation.

The experimental notebook is available in:

[`TP_final.ipynb`](TP_final.ipynb)

## 📈 Research Analytics

EmotiVision AI integrates an interactive analytics environment designed to explore model predictions during inference sessions.

### Prediction Score Distribution

The application displays model scores for all seven expression categories, allowing users to inspect the complete classification output rather than only the highest-scoring class.

### Live Score Trends

Interactive curves visualize how model scores change across analyzed samples.

### Session Statistics

The dashboard tracks:

- Total analyzed samples.
- Predicted class distributions.
- Average inference latency.
- Individual prediction scores.

### Prediction Timeline

Each analyzed sample generates a numerical prediction record containing:

- Prediction timestamp.
- Predicted expression class.
- Model score.
- Inference latency.

### Data Export

Session results can be exported in CSV format for further analysis and educational experimentation.

## 🛠️ Technology Stack

| Layer | Technologies |
|---|---|
| Programming | Python, JavaScript |
| Artificial Intelligence | Deep Learning |
| Deep Learning Framework | TensorFlow, Keras |
| Neural Architecture | CNN |
| Computer Vision | OpenCV |
| Backend | Flask |
| Frontend | HTML5, CSS3, JavaScript |
| Visualization | Interactive Charts |
| Experimentation | Jupyter Notebook |
| Dependency Management | pip |
| Version Control | Git, GitHub |
| Large File Management | Git LFS |

## 📂 Project Structure

```text
emotivision-ai/
│
├── screenshots/
│   ├── analytics.png
│   ├── happy.png
│   ├── live-camera.png
│   ├── neutral.png
│   └── surprise.png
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

| File / Directory | Description |
|---|---|
| `screenshots/` | Application previews and visual demonstrations |
| `app.py` | Flask application and inference backend |
| `templates/index.html` | Interactive frontend |
| `best_model_stable.keras` | Trained deep learning model |
| `TP_final.ipynb` | Experimental Jupyter notebook |
| `requirements.txt` | Python application dependencies |
| `.gitattributes` | Git LFS configuration |
| `.gitignore` | Git exclusion rules |
| `README.md` | Complete project documentation |

## 📦 Trained Model Availability

The trained model is included in the repository.

| Property | Description |
|---|---|
| Model File | `best_model_stable.keras` |
| Architecture | Convolutional Neural Network |
| Framework | TensorFlow / Keras |
| Input Resolution | 48 × 48 pixels |
| Output Classes | 7 |
| Model Format | Keras |
| Model Size | Approximately 56 MB |
| Distribution | Git Large File Storage (Git LFS) |

Git LFS allows the trained model to be distributed alongside the application source code.

The published model can be used directly for local inference without retraining the neural network.

## 🚀 Installation and Getting Started

### Prerequisites

- Python
- Git
- Git LFS
- A compatible web browser
- A webcam (optional, required only for live camera mode)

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

## 🖥️ How to Use

### Image Analysis Mode

1. Launch the application.
2. Select **Image analysis**.
3. Click **Choose image**.
4. Import a suitable facial image.
5. Explore the predicted expression class.
6. Review the model score distribution.
7. Explore the analytics dashboard.

### Live Camera Mode

1. Select **Live camera**.
2. Click **Start camera**.
3. Allow browser camera access.
4. Explore real-time model predictions.
5. Monitor prediction trends and session statistics.
6. Click **Stop** to release the camera.

### Export Session Results

1. Complete an image or webcam analysis session.
2. Navigate to the prediction timeline.
3. Click **Export CSV**.
4. Save the numerical results for further analysis.

## 🔁 Research Reproducibility

The repository provides:

- Original experimental notebook.
- Trained CNN model.
- Application source code.
- Frontend implementation.
- Dependency configuration.
- Local execution instructions.
- Application screenshots.
- Visual demonstrations of model predictions.

Exact reproduction of training results may depend on dataset availability, software versions, hardware and training configurations.

## 🔒 Privacy and Responsible AI

EmotiVision AI is designed for local educational and research experimentation.

The application interface indicates that numerical prediction outputs are retained in browser memory during a session and that images are not recorded in the session history.

Users should:

- Analyze images only with appropriate permission.
- Obtain informed consent before using camera-based analysis.
- Avoid processing sensitive or private images without authorization.
- Export session results responsibly.
- Interpret predictions as model-generated expression categories rather than verified emotional states.

## ✅ Project Completion

- [x] Facial expression dataset preparation.
- [x] Image preprocessing.
- [x] CNN model development.
- [x] Deep learning model training.
- [x] Model evaluation.
- [x] Trained model serialization.
- [x] Flask backend integration.
- [x] OpenCV face detection.
- [x] Real-time webcam inference.
- [x] Imported image analysis.
- [x] Interactive web interface.
- [x] Model score visualization.
- [x] Interactive analytics dashboard.
- [x] Prediction timeline.
- [x] CSV export.
- [x] Dependency configuration.
- [x] Trained model publication using Git LFS.
- [x] Application screenshots and visual demonstrations.
- [x] GitHub repository publication.
- [x] Complete project documentation.

## 🔮 Future Perspectives

The core project is completed. Potential extensions include:

- Public cloud deployment.
- Lightweight model optimization.
- ONNX model conversion.
- Browser-based inference.
- Expanded evaluation across diverse datasets.
- Improved robustness under different lighting conditions.
- Additional model benchmarking.
- Explainable AI visualization using Grad-CAM.
- Cross-platform application development.

## ⚠️ Research and Ethical Disclaimer

EmotiVision AI is an educational and research-oriented project.

The application predicts facial expression categories based on visual patterns. It does not determine a person's actual emotions, intentions, personality or psychological condition.

Model scores do not establish the correctness of individual predictions and must not be confused with overall model accuracy.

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