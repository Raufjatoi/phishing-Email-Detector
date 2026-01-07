import torch
import json
import argparse
import sys
from model import PhishingDetector

# Helper functions (same as train.py)
def tokenize(text):
    return text.lower().split()

def text_to_indices(text, vocab, max_len):
    tokens = tokenize(text)
    indices = [vocab.get(token, vocab["<UNK>"]) for token in tokens]
    if len(indices) < max_len:
        indices += [vocab["<PAD>"]] * (max_len - len(indices))
    else:
        indices = indices[:max_len]
    return indices

def load_model(model_path="model.pth", vocab_path="vocab.json"):
    with open(vocab_path, 'r') as f:
        vocab = json.load(f)
    
    # Hyperparams must match training
    EMBEDDING_DIM = 64
    HIDDEN_DIM = 128
    
    device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
    model = PhishingDetector(len(vocab), EMBEDDING_DIM, HIDDEN_DIM).to(device)
    model.load_state_dict(torch.load(model_path, map_location=device))
    model.eval()
    return model, vocab, device

def predict(text, model, vocab, device):
    max_len = 50
    indices = text_to_indices(text, vocab, max_len)
    tensor = torch.tensor([indices], dtype=torch.long).to(device)
    
    with torch.no_grad():
        output = model(tensor).item()
    
    return output

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Phishing Email Detector")
    parser.add_argument("--text", type=str, help="Email text to classify")
    parser.add_argument("--interactive", action="store_true", help="Run in interactive mode")
    
    args = parser.parse_args()
    
    try:
        model, vocab, device = load_model()
    except FileNotFoundError:
        print("Model or vocab not found. Please run train.py first.")
        sys.exit(1)

    if args.interactive:
        print("Phishing Detector (Type 'exit' to quit)")
        while True:
            try:
                text = input("Enter email text: ")
                if text.lower() == 'exit':
                    break
                prob = predict(text, model, vocab, device)
                label = "Phishing" if prob > 0.5 else "Legitimate"
                print(f"Prediction: {label} (Confidence: {prob*100:.2f}%)")
            except KeyboardInterrupt:
                break
    elif args.text:
        prob = predict(args.text, model, vocab, device)
        label = "Phishing" if prob > 0.5 else "Legitimate"
        print(f"Prediction: {label} (Confidence: {prob*100:.2f}%)")
    else:
        # Default to interactive if no args provided
        print("No arguments provided. Starting interactive mode...")
        print("Phishing Detector (Type 'exit' to quit)")
        while True:
            try:
                text = input("Email Body > ")
                if text.lower() == 'exit':
                    break
                prob = predict(text, model, vocab, device)
                label = "PHISHING" if prob > 0.5 else "LEGITIMATE"
                color = "\033[91m" if label == "PHISHING" else "\033[92m"
                reset = "\033[0m"
                print(f"Result: {color}{label}{reset} (Score: {prob*100:.2f}%)")
            except KeyboardInterrupt:
                break
