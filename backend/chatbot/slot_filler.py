class SlotFiller:
    def __init__(self):
        self.SLOTS = { #dictionary of intents along with respective dictionaries of required and optional entities
            #optional entities used for knowledge based response, comes later
            "greeting": {"required": [], "optional": []},
            "goodbye": {"required": [], "optional": []},

            "book_appointment": {
                "required": ["doctor_name", "date", "time"],  # CHANGED
                "optional": []
            },

            "cancel_appointment": {
                "required": ["appointment_id"],
                "optional": ["doctor_name", "date", "time"]  # CHANGED
            },

            "reschedule_appointment": {
                "required": ["appointment_id", "date", "time"],
                "optional": []
            },

            "list_appointments": {"required": [], "optional": []},

            "symptom_check": {
                "required": ["symptoms"],  # CHANGED
                "optional": []
            },

            "medicine_info": {
                "required": ["medicine_name"],  # CHANGED
                "optional": []
            },

            "doctor_info": {
                "required": ["doctor_name"],  # CHANGED
                "optional": []
            },

            "emergency": {"required": [], "optional": []}
        }

    def get_missing_slots(self, intent, entities):
        required_slots = self.SLOTS[intent]["required"]

        missing  = []

        for slot in required_slots:
            if slot not in entities: #probably need to handle messy input
                missing.append(slot)
        
        return missing


# note: Program only handles 1 slot at a time, have to add a loop for this during the conversation