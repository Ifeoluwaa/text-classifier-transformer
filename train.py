from data import TextDataset
from torch.utils.data import DataLoader, random_split
from model import TransformerModel
import torch
import torch.nn as nn

file_path = "/Users/lovey/Desktop/ClassifierData.csv"
dataset = TextDataset(file_path)

dataset_size = len(dataset)
train_size = int(0.8 * dataset_size)
val_size = dataset_size - train_size

train_dataset, val_dataset = random_split(dataset, [train_size, val_size])
train_loader = DataLoader(train_dataset, batch_size=4, shuffle=True)
val_loader = DataLoader(val_dataset, batch_size=4, shuffle=False)

"""for inputs, labels in dataloader:
    print(inputs)
    print(labels)
    break"""

#Model setup
vocab_size = len(dataset.word_to_idx)
num_classes = len(dataset.label_to_idx)
embed_dim = 16

model = TransformerModel(vocab_size, embed_dim, num_classes)

#Loss and optimizer
loss_fn = nn.CrossEntropyLoss()
optimizer = torch.optim.Adam(model.parameters(), lr= 0.001)

#Early stopping
best_val_acc = 0
patience = 3
epochs_no_improve = 0

#Training loop
epochs = 25
for epoch in range(epochs):
    train_total_loss = 0
    train_total = 0
    train_correct = 0
    
    val_total = 0
    val_total_loss = 0
    val_correct = 0
    
    model.train()
    
    for inputs, labels in train_loader:
        outputs = model(inputs)   #forward
        loss = loss_fn(outputs, labels)
        
        optimizer.zero_grad()  #Backward
        loss.backward()
        optimizer.step()    #Update
        
        train_total_loss += loss.item()
        
        preds = torch.argmax(outputs, dim=1)
        train_correct += (preds == labels).sum().item()
        train_total += labels.size(0)
        
    model.eval()
    
    with torch.no_grad():
        for inputs, labels in val_loader:
            outputs = model(inputs)
            loss = loss_fn(outputs, labels)
            
            val_total_loss += loss.item()
            
            preds = torch.argmax(outputs, dim=1)
            val_correct += (preds == labels).sum().item()
            val_total += labels.size(0)
            
    
    train_avg_loss = train_total_loss / len(train_loader)
    train_accuracy = train_correct / train_total

    val_avg_loss = val_total_loss / len(val_loader)
    val_accuracy = val_correct / val_total
    
    if val_accuracy > best_val_acc:
        best_val_acc = val_accuracy
        epochs_no_improve = 0
        torch.save(model.state_dict(), "best_model.pth")
    else:
        epochs_no_improve += 1
    
    if epochs_no_improve >= patience:
        print("Early stopping triggered")
        break
        
    print(
    f"Epoch {epoch+1}, "
    f"Train Loss: {train_avg_loss:.4f}, Train Acc: {train_accuracy:.4f}, "
    f"Val Loss: {val_avg_loss:.4f}, Val Acc: {val_accuracy:.4f}"
)

#Best saved model after training    
model.load_state_dict(torch.load("best_model.pth"))

import json

# Save metadata
metadata = {
    "word_to_idx": dataset.word_to_idx,
    "label_to_idx": dataset.label_to_idx,
    "max_len": dataset.max_len
}

with open("metadata.json", "w") as f:
    json.dump(metadata, f) 
    
    