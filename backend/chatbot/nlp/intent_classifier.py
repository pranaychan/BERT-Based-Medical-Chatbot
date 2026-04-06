import dataset.dataset_chatbot as dt #Importing dataset_chatbot.py
from sklearn.model_selection import train_test_split
from transformers import BertTokenizer
import torch
from torch.utils.data import Dataset
from transformers import BertForSequenceClassification
from torch.utils.data import DataLoader
from torch.optim import AdamW
from transformers import logging

logging.set_verbosity_error()

#List of all texts and labels in dataset
texts = [x[0] for x in dt.training]
labels = [x[1] for x in dt.training]

#train_test_split
train_text, split_text, train_label, split_label = train_test_split(texts, labels, test_size = 0.20, random_state = 42, stratify = labels) #preserves class proportions
#Validation is used to guide the training, we have not explicitly tested the model yet

#splitting validation set into test and val
val_text, test_text, val_label, test_label = train_test_split(split_text, split_label, test_size = 0.5, random_state = 42, stratify = split_label)

#Unique labels
unique_labels = sorted(set(labels))

#label 2 id and id 2 label dictionary (opposites)
label2id = {label: idx for idx, label in enumerate(unique_labels)}
id2label = {idx: label for label, idx in label2id.items()}

train_label_ids = [label2id[label] for label in train_label] #label ids for every label in training set
val_label_ids = [label2id[label] for label in val_label] #label ids for validation set
test_label_ids = [label2id[label] for label in test_label]

#tokenizer model
tokenizer = BertTokenizer.from_pretrained('bert-base-uncased')

#training encoding
train_encodings = tokenizer(
    train_text,
    padding = True, #To ensure output embeddings are same length
    truncation = True, #To limit size of sentences to reduce token size
    return_tensors = "pt" #python tensor
)

#validation encoding
val_encodings = tokenizer(
    val_text,
    padding = True,
    truncation = True,
    return_tensors = "pt",
)

#testing encodings
test_encodings = tokenizer(
    test_text,
    padding = True,
    truncation = True,
    return_tensors = "pt"
)

class IntentDataset(Dataset):
    def __init__(self, encodings, labels):
        self.encodings = encodings #encoded values
        self.labels = labels #labels

    def __getitem__(self, idx):
        item = {key: val[idx] for key, val in self.encodings.items()} #keys with tensor values
        item["labels"] = torch.tensor(self.labels[idx]) #label value for 'label' key
        return item
    
    def __len__(self):
        return len(self.labels)
        
train_dataset = IntentDataset(train_encodings, train_label_ids)
train_loader = DataLoader(train_dataset, batch_size = 8, shuffle = True)

val_dataset = IntentDataset(val_encodings, val_label_ids)
val_loader = DataLoader(val_dataset, batch_size = 8) #validation must not shuffle as that should be deterministic

test_dataset = IntentDataset(test_encodings, test_label_ids)
test_loader = DataLoader(test_dataset, batch_size = 8)

model = BertForSequenceClassification.from_pretrained(
    "bert-base-uncased",
    num_labels = len(label2id) #we can use unique_labels also
)

for name, param in model.bert.named_parameters(): #for the name and the parameter in the berts parameters
    if "encoder.layer.10" in name or "encoder.layer.11" in name: #freeze layers till 10, leave rest unfrozen
        param.requires_grad = True
    else:
        param.requires_grad = False

optimizer = AdamW(model.parameters(), lr=2e-5)

patience = 3 #to stop model training after no improvement
best_val_acc = 0 #best validation accuracy 
epochs_without_improvement = 0 #related to the patience parameter
best_model_state = None #to save model.pt with best model state

for epoch in range(30):

    model.train()
    total_loss = 0
    for batch in train_loader:

        optimizer.zero_grad() #initialize gradient 

        outputs = model(
            input_ids = batch["input_ids"],
            attention_mask = batch["attention_mask"],
            labels = batch["labels"]
        )

        loss = outputs.loss #computes loss
        loss.backward() #backward pass
        optimizer.step() #weight updation
        total_loss += loss.item() #to track epoch loss

    print(f"Epoch {epoch + 1}, epoch loss: {total_loss/len(train_loader)}")

    #-----Validate-----
    model.eval()

    correct = 0
    total = 0

    #tracking validation loss
    val_loss = 0

    with torch.no_grad():
        for batch in val_loader:

            outputs = model(
                input_ids = batch["input_ids"],
                attention_mask = batch["attention_mask"], #labels are only needed to compute loss, here we are only checking accuracy
                labels = batch["labels"] #labels required cuz we are not doing pure inference, we are also computing loss
            )

            val_loss += outputs.loss.item()

            preds = torch.argmax(outputs.logits, dim = 1)
            correct += (preds == batch["labels"]).sum().item() #item wise checking.sum() item() gives int from tensor
            total += len(batch["labels"])
    
    val_loss /= len(val_loader)
    val_acc = correct/total
    print(f"Validation acuracy: {val_acc}")

    if val_acc > best_val_acc:
        best_val_acc = val_acc
        epochs_without_improvement = 0
        best_model_state = model.state_dict()
    else:
        epochs_without_improvement += 1
    
    if epochs_without_improvement >= patience:
        print("Early stopping triggered")
        break

model.load_state_dict(best_model_state) #model should be saved before testing

#testing
model.eval()

correct = 0
total = 0

with torch.no_grad():
    for batch in test_loader:
        outputs = model(
            input_ids=batch["input_ids"],
            attention_mask=batch["attention_mask"]
        )

        preds = torch.argmax(outputs.logits, dim = 1)
        correct += (preds == batch["labels"]).sum().item()
        total += len(batch["labels"])

test_acc = correct / total
print(f"Final Test Accuracy: {test_acc * 100:.2f}%")

torch.save(model.state_dict(), "model.pt") #./ means current working directory, to save it in backend