class DialogueManager:
    def __init__(self, slot_filler):
        self.slot_filler = slot_filler #slot_filler.py

    def next_step(self, state):
        intent = state["intent"]
        entities = state["entities"]

        if intent is None:
            return {
                "action" : "ask_intent"
            }

        missing_slots = self.slot_filler.get_missing_slots(intent, entities)

        if missing_slots:
            return {
                "action" : "ask_slot",
                "slot" : missing_slots[0]
            }
        
        if intent == "goodbye":
            return {
                "action" : "exit"
            }
        
        return {
            "action" : "execute",
            "intent" : intent,
            "entities" : entities
        }
