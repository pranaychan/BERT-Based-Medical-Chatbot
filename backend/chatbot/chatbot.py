import torch
from transformers import BertTokenizer, BertForSequenceClassification, logging
from chatbot.state_manager import StateManager
from chatbot.slot_filler import SlotFiller
from chatbot.dialogue_manager import DialogueManager
from chatbot.response_builder import ResponseBuilder
from chatbot.nlp.entity_extractor import extract_entities
import chatbot.dataset.dataset_chatbot as dt

logging.set_verbosity_error()

state_manager = StateManager()
slot_filler = SlotFiller()
dialogue_manager = DialogueManager(slot_filler)
response_builder = ResponseBuilder()

labels = [x[1] for x in dt.training]
unique_labels = sorted(set(labels))

label2id = {label: idx for idx, label in enumerate(unique_labels)}
id2label = {idx: label for label, idx in label2id.items()}

model = BertForSequenceClassification.from_pretrained(
    "bert-base-uncased",
    num_labels=len(unique_labels)
)

model.load_state_dict(
    torch.load(
        r"C:\Users\pranay\Self projects\Medical Chatbot BERT\backend\chatbot\nlp\model.pt",
        weights_only=True
    )
)

model.eval()


tokenizer = BertTokenizer.from_pretrained('bert-base-uncased')


def predict_intent(text):
    inputs = tokenizer(
        text,
        padding=True,
        truncation=True,
        return_tensors="pt"
    )

    with torch.no_grad():
        outputs = model(**inputs)

    probs = torch.softmax(outputs.logits, dim=1)

    confidence, pred = torch.max(probs, dim=1)

    confidence = confidence.item()
    pred = pred.item()

    intent = id2label[pred]

    if confidence < 0.6:
        return "fallback", confidence

    return intent, confidence

if __name__ == "__main__":
    print("Bot: Welcome! This is a medical chatbot assistant")

    while True:
        user_input = input("You: ")

        state = state_manager.get_state()

        intent, confidence = predict_intent(user_input)
        entities = extract_entities(user_input)

        #if already in a flow, ignore fallback
        if intent == "fallback" and state["intent"] is None:
            print("Bot:", "I'm not sure I understood that. Could you rephrase?")
            continue

        if state["intent"] is None:
            state_manager.update(intent, entities)
        else:
            state_manager.update(None, entities)

        state = state_manager.get_state()

        action = dialogue_manager.next_step(state)

        response = response_builder.build(action)

        if action["action"] == "exit":
            print("Bot: Goodbye!")
            break

        print("Bot:", response)

        if action["action"] == "execute":
            state_manager.reset()

