import pandas as pd
import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import Dataset, DataLoader
from sklearn.model_selection import train_test_split
from collections import Counter
import json
import numpy as np
from model import PhishingDetector
import os

# Configuration
MAX_VOCAB_SIZE = 5000
MAX_SEQ_LEN = 50
BATCH_SIZE = 32
EMBEDDING_DIM = 64
HIDDEN_DIM = 128
LEARNING_RATE = 0.001
EPOCHS = 15

def tokenize(text):
    return text.lower().split()

def build_vocab(texts, max_size):
    all_words = []
    for text in texts:
        all_words.extend(tokenize(text))
    count = Counter(all_words)
    # Add <PAD> and <UNK>
    vocab = {"<PAD>": 0, "<UNK>": 1}
    for word, _ in count.most_common(max_size - 2):
        vocab[word] = len(vocab)
    return vocab

def text_to_indices(text, vocab, max_len):
    tokens = tokenize(text)
    indices = [vocab.get(token, vocab["<UNK>"]) for token in tokens]
    if len(indices) < max_len:
        indices += [vocab["<PAD>"]] * (max_len - len(indices))
    else:
        indices = indices[:max_len]
    return indices

class EmailDataset(Dataset):
    def __init__(self, texts, labels, vocab, max_len):
        self.texts = texts
        self.labels = labels
        self.vocab = vocab
        self.max_len = max_len

    def __len__(self):
        return len(self.texts)

    def __getitem__(self, idx):
        text = self.texts[idx]
        label = self.labels[idx]
        indices = text_to_indices(text, self.vocab, self.max_len)
        return torch.tensor(indices, dtype=torch.long), torch.tensor(label, dtype=torch.float)

def train():
    print("Loading dataset...")
    if not os.path.exists("dataset.csv"):
        print("Error: dataset.csv not found. Run generate_data.py first.")
        return

    df = pd.read_csv("dataset.csv")
    texts = df['text'].values
    labels = df['label'].values

    print("Building vocabulary...")
    vocab = build_vocab(texts, MAX_VOCAB_SIZE)
    # Save vocab
    with open('vocab.json', 'w') as f:
        json.dump(vocab, f)

    # Split data
    X_train, X_test, y_train, y_test = train_test_split(texts, labels, test_size=0.2, random_state=42)

    train_dataset = EmailDataset(X_train, y_train, vocab, MAX_SEQ_LEN)
    test_dataset = EmailDataset(X_test, y_test, vocab, MAX_SEQ_LEN)

    train_loader = DataLoader(train_dataset, batch_size=BATCH_SIZE, shuffle=True)
    test_loader = DataLoader(test_dataset, batch_size=BATCH_SIZE)

    device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
    print(f"Using device: {device}")

    model = PhishingDetector(len(vocab), EMBEDDING_DIM, HIDDEN_DIM).to(device)
    criterion = nn.BCELoss()
    optimizer = optim.Adam(model.parameters(), lr=LEARNING_RATE)

    print("Starting training...")
    for epoch in range(EPOCHS):
        model.train()
        total_loss = 0
        for texts_batch, labels_batch in train_loader:
            texts_batch, labels_batch = texts_batch.to(device), labels_batch.to(device)

            optimizer.zero_grad()
            outputs = model(texts_batch).squeeze()
            loss = criterion(outputs, labels_batch)
            loss.backward()
            optimizer.step()
            total_loss += loss.item()

        # Validation
        model.eval()
        correct = 0
        total = 0
        with torch.no_grad():
            for texts_batch, labels_batch in test_loader:
                texts_batch, labels_batch = texts_batch.to(device), labels_batch.to(device)
                outputs = model(texts_batch).squeeze()
                predicted = (outputs > 0.5).float()
                total += labels_batch.size(0)
                correct += (predicted == labels_batch).sum().item()
        
        acc = correct / total
        print(f"Epoch [{epoch+1}/{EPOCHS}], Loss: {total_loss/len(train_loader):.4f}, Val Acc: {acc:.4f}")

    # Save model
    torch.save(model.state_dict(), "model.pth")
    print("Model saved to model.pth")

if __name__ == "__main__":
    train()
