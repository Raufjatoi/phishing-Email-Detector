# Phishing Email Detector

A Deep Learning based phishing email detector using PyTorch and LSTM (Long Short-Term Memory) networks. This project demonstrates how to classify emails as "Phishing" or "Legitimate" using natural language processing (NLP).

## Features
- **Synthetic Data Generation**: Generates a customizable dataset of Phishing vs. Legitimate emails.
- **Deep Learning Model**: Uses PyTorch `nn.LSTM` for sequence modeling.
- **CLI Interface**: Easy-to-use terminal interface for real-time predictions.
- **High Accuracy**: effective detection on the generated dataset.

## Project Structure
- `generate_data.py`: Script to create the synthetic dataset (`dataset.csv`).
- `train.py`: Handles data loading, preprocessing, and model training. Saves `model.pth`.
- `model.py`: Contains the `PhishingDetector` Neural Network class.
- `predict.py`: The main entry point for using the model to classify emails.
- `requirements.txt`: List of Python dependencies.

## Installation

1.  **Clone or Download** the repository.
2.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```
    *Note: You need PyTorch installed. If you don't have it, visit [pytorch.org](https://pytorch.org/).*

## Usage Guide

### 1. Generate Data
First, create the dataset. This script generates 1000 sample emails.
```bash
python generate_data.py
```
Output: `dataset.csv`

### 2. Train the Model
Train the LSTM model on the generated data.
```bash
python train.py
```
Output: `model.pth` (Weights) and `vocab.json` (Vocabulary mapping).
*Typical accuracy: >90%*

### 3. Make Predictions
You can use the model in two ways:

**Interactive Mode (Recommended):**
```bash
python predict.py
```
Then type your email body. Type `exit` to quit.

**Single Command:**
```bash
python predict.py --text "URGENT: Your account is suspended. Click here."
```

## Model Details
- **Architecture**: Embedding(64) -> LSTM(128) -> Linear(1) -> Sigmoid
- **Vocabulary Size**: 5000 (Top words)
- **Sequence Length**: 50 tokens
- **Loss Function**: Binary Cross Entropy (BCELoss)
- **Optimizer**: Adam

## Example
**Input:** `Hey, are we still on for lunch?`
**Output:** `Legitimate (Confidence: 1.23%)`

**Input:** `Security Alert: Suspicious login. Verify now: http://fake-link.com`
**Output:** `Phishing (Confidence: 99.85%)`
