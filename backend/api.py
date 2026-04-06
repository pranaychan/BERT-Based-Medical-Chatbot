from fastapi import FastAPI
from pydantic import BaseModel

from chatbot.chatbot import predict_intent
from chatbot.state_manager import StateManager
from chatbot.slot_filler import SlotFiller
from chatbot.dialogue_manager import DialogueManager
from chatbot.response_builder import ResponseBuilder
from chatbot.nlp.entity_extractor import extract_entities
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

@app.get("/")
def root():
    return {"message": "API is running"}

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

state_manager = StateManager()
slot_filler = SlotFiller()
dialogue_manager = DialogueManager(slot_filler)
response_builder = ResponseBuilder()

class ChatRequest(BaseModel):
    message: str

@app.post("/chat")
def chat(req: ChatRequest):
    user_input = req.message

    state = state_manager.get_state()

    intent, confidence = predict_intent(user_input)
    entities = extract_entities(user_input)

    if intent == "fallback" and state["intent"] is None:
        return {"response": "I'm not sure I understood that. Could you rephrase?",
                "exit": False
            }
    
    if state["intent"] is None: # IMPORTANT: Code does not handle intent change
        state_manager.update(intent, entities)
    else:
        state_manager.update(None, entities)

    state = state_manager.get_state()
    action = dialogue_manager.next_step(state)
    response = response_builder.build(action)
    exit_flag = False

    if action["action"] == "execute":
        state_manager.reset()

    if action["action"] == "exit": 
        exit_flag = True

    if action["action"] == "exit":
        return {"response": response, "exit": exit_flag}

    return {"response": response, "exit": exit_flag}
