import torch
import torch.nn as nn

class PhishingDetector(nn.Module):
    def __init__(self, vocab_size, embedding_dim, hidden_dim):
        super(PhishingDetector, self).__init__()
        self.embedding = nn.Embedding(vocab_size, embedding_dim, padding_idx=0)
        self.lstm = nn.LSTM(embedding_dim, hidden_dim, batch_first=True)
        self.fc = nn.Linear(hidden_dim, 1)
        self.sigmoid = nn.Sigmoid()

    def forward(self, x):
        # x shape: (batch_size, seq_len)
        embedded = self.embedding(x)  # (batch_size, seq_len, embedding_dim)
        output, (hidden, cell) = self.lstm(embedded) # output: (batch_size, seq_len, hidden_dim)
        
        # Max pooling across the sequence dimension (ignores padding effects better)
        pooled, _ = torch.max(output, dim=1) # (batch_size, hidden_dim)
        
        prediction = self.sigmoid(self.fc(pooled))
        return prediction
