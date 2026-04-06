class StateManager:
    def __init__(self):
        self.state = {
            "intent": None,
            "entities": {}
        }

    def get_state(self): #current state
        return self.state
    
    def update(self, new_intent, new_entities): #updated state
        if new_intent is not None:
            self.state["intent"] = new_intent

        self.state["entities"].update(new_entities)
    
    def reset(self):
        self.state = {
            "intent": None,
            "entities": {}
        }