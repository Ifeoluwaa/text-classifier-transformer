import torch
import json
from model import TransformerModel

# Load metadata
with open("metadata.json", "r") as f:
    metadata = json.load(f)

word_to_idx = metadata["word_to_idx"]
label_to_idx = metadata["label_to_idx"]
max_len = metadata["max_len"]

idx_to_label = {idx: label for label, idx in label_to_idx.items()}

# Recreate model
vocab_size = len(word_to_idx)
num_classes = len(label_to_idx)
embed_dim = 16

model = TransformerModel(vocab_size, embed_dim, num_classes)

# Load weights
model.load_state_dict(torch.load("best_model.pth"))
model.eval()

import string

def clean_text(text):
    text = text.lower()
    text = text.translate(str.maketrans('', '', string.punctuation))
    return text

def predict(text):
    text = clean_text(text)
    words = text.split(" ")

    word_indices = []
    for word in words:
        if word in word_to_idx:
            word_indices.append(word_to_idx[word])
        else:
            word_indices.append(0)

    if len(word_indices) < max_len:
        word_indices.extend([0] * (max_len - len(word_indices)))
    else:
        word_indices = word_indices[:max_len]

    x = torch.tensor(word_indices, dtype=torch.long).unsqueeze(0)

    with torch.no_grad():
        output = model(x)
        predicted_class = torch.argmax(output, dim=1).item()

    return idx_to_label[predicted_class]

if __name__ == "__main__":
    print("Model is ready! Type 'exit' to stop.\n")
    
    while True:
        user_input = input("Enter text: ")
        
        if user_input.lower() == "exit":
            print("Goodbye!")
            break
        
        prediction = predict(user_input)
        print(f"Prediction: {prediction}\n")