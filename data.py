import torch

file_path = "/Users/lovey/Desktop/ClassifierData.csv"
import pandas as pd
import string

class TextDataset():
    def __init__(self, file_path):
        self.data = pd.read_csv(file_path)
        self.max_len = 6
        
        labels = sorted(self.data["label"].unique())
        self.label_to_idx = {}
        
        for i, label in enumerate(labels):
            self.label_to_idx[label] = i
        
        self.words = []
        for sentence in self.data["text"]:
            sentence = self.clean_text(sentence)
            words = sentence.split(" ")
            self.words.extend(words)
        
        unique_words = sorted(set(self.words))    
        self.word_to_idx = {"<PAD>":0}
        for j, word in enumerate(unique_words, start=1):
            self.word_to_idx[word] = j
    
    def clean_text(self, text):
        text = text.lower()
        text = text.translate(str.maketrans('', '', string.punctuation))
        return text
    
    
    def __len__(self):
        return len(self.data)
        
    def __getitem__(self, idx):
        row = self.data.iloc[idx]
        text = row["text"]
        label = row["label"]
        label_idx = self.label_to_idx[label]
        
        text = self.clean_text(text)
        words = text.split(" ")
        word_indices = []
        for word in words:
            word_indices.append(self.word_to_idx[word])
        
        if len(word_indices) < self.max_len:
            padding_needed = self.max_len - len(word_indices)
            word_indices.extend([0] * padding_needed)
            
        if len(word_indices) > self.max_len:
            word_indices = word_indices[:self.max_len]
            
        word_indices = torch.tensor(word_indices, dtype=torch.long)
        label_idx = torch.tensor(label_idx, dtype= torch.long)
            
        return word_indices, label_idx
            
dataset = TextDataset(file_path)

if __name__ == "__main__":
    print(len(dataset))
    print(dataset[7])
    print(type(dataset[7][0]))
    print(type(dataset[7][1]))
    print(dataset[7][0].shape)