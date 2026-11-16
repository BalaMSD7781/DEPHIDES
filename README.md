# 🛡️ DEPHIDES: Deep Learning Based Phishing URL Detection System

A highly accurate, sequence-based lexical analysis tool designed to detect zero-day phishing URLs using a hybrid **Character-Level Convolutional Neural Network and Bidirectional LSTM (CNN + BiLSTM)** architecture.

This project builds upon the foundational research of [DEPHIDES (IEEE)](https://ieeexplore.ieee.org/document/10388305) by heavily modifying the original CNN architecture. By introducing sequential modeling (BiLSTM), the model better captures the forward and backward contextual relationships inherent in typosquatting and complex phishing attacks.

---

## 🚀 Live Terminal Demonstration
The model features an interactive Command Line Interface for real-time URL scanning, capable of detecting sophisticated zero-day phishing attempts instantly:

![CLI Demo](assets/Prediction.png) 

---

## 🧠 Model Architecture

Traditional Machine Learning models treat URLs as a "bag of words," completely missing the sequential context. DEPHIDES reads URLs character-by-character sequentially using:
* **1D Convolutional Layers (7 Layers):** To extract spatial features and catch malicious keyword stuffing.
* **BiLSTM Layers:** To understand the forward and backward sequential context of the URL string.

### Pipeline Overview:
`Input URL` ➔ `Character Tokenization` ➔ `Embedding Layer (128-dim)` ➔ `CNN Feature Extraction` ➔ `Batch Normalization + Dropout` ➔ `BiLSTM Layer` ➔ `Dense Softmax Classifier` ➔ **`Prediction`**

---

## 📊 Performance & Results

The proposed **CNN + BiLSTM** architecture was rigorously benchmarked against standard Deep Learning and Traditional Machine Learning models using a testing set of over 515,000 unseen URLs.

### Final Master Comparison
![Master Comparison Graph](assets/Model_Comparison.png)

### Champion Model Metrics (CNN + BiLSTM)
* **Test Accuracy:** 98.95%
* **Precision:** 0.99
* **Recall:** 0.99
* **F1-Score:** 0.99

**Confusion Matrix (515,080 Test URLs):**
![Confusion Matrix](test_results/cnn_bilstm/confusion_matrix.png)

---

## ⚡ Quick Start

```bash
git clone https://github.com/BalaMSD7781/DEPHIDES.git
cd DEPHIDES
python -m venv venv && venv\Scripts\activate   # Linux/macOS: source venv/bin/activate
pip install -r requirements.txt

# Interactive phishing scanner (uses test_results/cnn_bilstm/best_model.h5)
python src/predict.py
```

**Retraining:** `src/dl.py` was run on Kaggle (GPU). Download the dataset (see [`dataset/README.md`](dataset/README.md)), then point `dataset_dir` in `src/dl.py` at your local `dataset/big_dataset` folder. After training, `src/generate_graphs.py` rebuilds every plot in `test_results/`.

---

## 📂 Repository Structure


```text
DEPHIDES/
├── assets/                  # Diagrams and presentation graphics
├── dataset/
│   └── README.md            # Dataset details and download link (5.2M URLs, not committed)
├── src/                     # Core Source Code
│   ├── dl.py                # Main training pipeline 
│   ├── dl_models.py         # Keras architecture definitions
│   ├── predict.py           # Real-time CLI deployment script
│   ├── generate_graphs.py   # Automated data visualization script
│   └── tokenizer.pkl        # Character-level vocabulary mapping
├── test_results/            # Automated benchmarking and graph outputs
│   ├── cnn_bilstm/          # CNN + BiLSTM results and best_model.h5 (used by predict.py)
│   ├── ann_base/            # Artificial Neural Network Baseline Results
│   ├── rnn_base/            # Recurrent Neural Network Baseline Results
│   ├── NB/                  # Naive Bayes Baseline Results
│   ├── RF/                  # Random Forest Baseline Results
│   └── SVM/                 # Support Vector Machines Baseline Results
├── requirements.txt         # Python dependencies
├── .gitignore               # Excludes large binaries and datasets
└── README.md                # Project documentation
```

---

## 🙏 Acknowledgements

Based on *DEPHIDES: Deep Learning Based Phishing Detection System* ([IEEE](https://ieeexplore.ieee.org/document/10388305)). The dataset was created by Ebubekir Büber.
