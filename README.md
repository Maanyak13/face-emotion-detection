# 😊 Face Emotion Detection using Deep Learning

An AI-powered **Face Emotion Detection** system that recognizes human facial emotions in real time using a laptop webcam. The project leverages **Computer Vision** and **Deep Learning** techniques to detect faces and classify emotions into seven different categories.

---

## 📌 Project Overview

This project uses a **Convolutional Neural Network (CNN)** trained on the **FER2013 Facial Expression Recognition Dataset** to identify facial emotions from live webcam input.

The system performs the following tasks:

- Captures live video using the laptop webcam.
- Detects human faces using OpenCV Haar Cascade.
- Preprocesses detected face images.
- Predicts the facial emotion using a trained CNN model.
- Displays the predicted emotion in real time.

---

## 🚀 Features

- Real-time webcam emotion detection
- Face detection using OpenCV
- CNN-based emotion classification
- Supports 7 emotion classes
- Live emotion prediction on detected faces
- Easy to run and lightweight implementation

---

## 🎯 Emotion Classes

The model classifies facial expressions into the following emotions:

- 😠 Angry
- 🤢 Disgust
- 😨 Fear
- 😀 Happy
- 😢 Sad
- 😲 Surprise
- 😐 Neutral

---

## 🧠 Technologies Used

- Python
- OpenCV
- TensorFlow
- Keras
- NumPy
- CNN (Convolutional Neural Network)

---

## 📂 Project Structure

```
emotion_main/
│
├── dataset/
│   └── fer2013/
│       ├── train/
│       └── test/
│
├── emotion_model.h5
├── train_model.py
├── emotion_detection.py
├── evaluate_model.py
├── haarcascade_frontalface_default.xml
├── README.md
└── requirements.txt
```

---

## 📊 Dataset

**Dataset:** FER2013 Facial Expression Recognition Dataset

- 35,000+ grayscale facial images
- Image Size: 48 × 48 pixels
- 7 emotion categories
- Training and testing split

---

# ⚙️ Model Architecture

The CNN architecture consists of:

- Convolution Layer (32 Filters)
- Max Pooling Layer
- Convolution Layer (64 Filters)
- Max Pooling Layer
- Flatten Layer
- Dense Layer (128 Neurons)
- Dropout Layer
- Output Layer (Softmax with 7 Classes)

---

# 📈 Model Performance

The trained CNN model was evaluated on the FER2013 test dataset.

| Metric | Score |
|---------|--------|
| Accuracy | **54.03%** |
| Precision | **53.18%** |
| Recall | **54.03%** |
| F1 Score | **53.38%** |

---

## 📋 Detailed Classification Report

| Emotion | Precision | Recall | F1-Score |
|----------|-----------|---------|----------|
| Angry | 0.42 | 0.42 | 0.42 |
| Disgust | 0.61 | 0.43 | 0.51 |
| Fear | 0.44 | 0.37 | 0.40 |
| Happy | 0.66 | 0.79 | 0.72 |
| Sad | 0.50 | 0.49 | 0.49 |
| Surprise | 0.42 | 0.38 | 0.40 |
| Neutral | 0.72 | 0.68 | 0.70 |

---

# 📊 Evaluation Summary

The model performs best on:

- Happy 😊
- Neutral 😐

The comparatively lower performance on emotions such as **Fear** and **Surprise** is mainly due to the complexity and similarity of facial expressions within the FER2013 dataset.

---

# ▶️ Installation

Clone the repository

```bash
git clone https://github.com/your-username/face-emotion-detection.git
```

Move into the project directory

```bash
cd face-emotion-detection
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

# ▶️ Train the Model

```bash
python train_model.py
```

The trained model will be saved as

```
emotion_model.h5
```

---

# ▶️ Evaluate the Model

```bash
python evaluate_model.py
```

The evaluation script computes:

- Accuracy
- Precision
- Recall
- F1 Score
- Classification Report
- Confusion Matrix

---

# ▶️ Run Real-Time Emotion Detection

```bash
python emotion_detection.py
```

The application opens the laptop webcam and predicts emotions in real time.

---

# 🔄 Workflow

```
FER2013 Dataset
        │
        ▼
Data Preprocessing
        │
        ▼
CNN Model Training
        │
        ▼
Model Evaluation
        │
        ▼
Saved Model (.h5)
        │
        ▼
Laptop Webcam
        │
        ▼
Face Detection
        │
        ▼
Emotion Prediction
```

---

# 📌 Future Improvements

- Improve model accuracy using transfer learning.
- Replace Haar Cascade with MTCNN or YOLO face detector.
- Deploy using Streamlit or Flask.
- Support multiple face detection simultaneously.
- Improve performance under different lighting conditions.
- Add emotion analytics dashboard.

---

# 👩‍💻 Author

**MAANYA K**

Artificial Intelligence & Data Science

MS Ramaiah Institute of Technology

---

## ⭐ If you found this project useful, consider giving it a star!
