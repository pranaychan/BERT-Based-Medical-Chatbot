import random

class ResponseBuilder:
    def __init__(self):
        self.slot_questions = {
            "doctor_name": "Which doctor would you like to consult?",
            "date": "What date would you prefer?",
            "time": "What time works for you?",
            "symptoms": "Can you describe your symptoms?",
            "medicine_name": "Which medicine are you asking about?"
        }

    def build(self, action_result):
        if action_result["action"] == "ask_slot":
            slot = action_result["slot"]
            return self.slot_questions.get(slot)

        if action_result["action"] == "execute":
            intent = action_result["intent"]
            entities = action_result["entities"]

            if intent == "greeting":
                return random.choice([
                    "Hello! How can I assist you today?",
                    "Hi there! What can I help you with?",
                    "Hey! How can I help?",
                    "Greetings! What do you need today?",
                    "Hello! How can I help you today?"
                ])

            if intent == "goodbye":
                return random.choice([
                    "Goodbye! Take care.",
                    "See you later!",
                    "Take care! Have a great day.",
                    "Bye! Stay safe.",
                    "Catch you later!"
                ])

            if intent == "book_appointment":
                return random.choice([
                    f"Your appointment with {entities.get('doctor_name')} is booked on {entities.get('date')} at {entities.get('time')}.",
                    f"You're all set! Appointment with {entities.get('doctor_name')} on {entities.get('date')} at {entities.get('time')}.",
                    f"Confirmed! {entities.get('doctor_name')} on {entities.get('date')} at {entities.get('time')}.",
                    f"Booking successful for {entities.get('doctor_name')} on {entities.get('date')} at {entities.get('time')}.",
                    f"Done! You’ll meet {entities.get('doctor_name')} on {entities.get('date')} at {entities.get('time')}."
                ])

            if intent == "cancel_appointment":
                return random.choice([
                    "Your appointment has been cancelled.",
                    "The appointment is successfully cancelled.",
                    "Done, your appointment is cancelled.",
                    "I've cancelled your appointment.",
                    "Your booking has been removed."
                ])

            if intent == "reschedule_appointment":
                return random.choice([
                    f"Your appointment has been rescheduled to {entities.get('date')} at {entities.get('time')}.",
                    f"Done! Your new appointment is on {entities.get('date')} at {entities.get('time')}.",
                    f"Rescheduled successfully to {entities.get('date')} at {entities.get('time')}.",
                    f"Your appointment is now set for {entities.get('date')} at {entities.get('time')}.",
                    f"All set! New timing: {entities.get('date')} at {entities.get('time')}."
                ])

            if intent == "list_appointments":
                return random.choice([
                    "Here are your upcoming appointments.",
                    "These are your scheduled appointments.",
                    "Here’s what you have lined up.",
                    "Your upcoming bookings are listed below.",
                    "Here are the appointments you’ve booked."
                ])

            if intent == "symptom_check":
                return random.choice([
                    f"Based on your symptoms ({', '.join(entities.get('symptoms', []))}), I recommend consulting a doctor.",
                    f"Your symptoms ({', '.join(entities.get('symptoms', []))}) suggest you should see a doctor.",
                    f"It’s best to consult a doctor for symptoms like {', '.join(entities.get('symptoms', []))}.",
                    f"Given your symptoms ({', '.join(entities.get('symptoms', []))}), a medical consultation is advised.",
                    f"You should consider seeing a doctor for {', '.join(entities.get('symptoms', []))}."
                ])

            if intent == "medicine_info":
                return random.choice([
                    f"Here is the information about {entities.get('medicine_name')}.",
                    f"Let me tell you about {entities.get('medicine_name')}.",
                    f"Here’s what you need to know about {entities.get('medicine_name')}.",
                    f"Details for {entities.get('medicine_name')} are as follows.",
                    f"This is the information available for {entities.get('medicine_name')}."
                ])

            if intent == "doctor_info":
                return random.choice([
                    f"Here is the information about Dr. {entities.get('doctor_name')}.",
                    f"Let me give you details about Dr. {entities.get('doctor_name')}.",
                    f"Here’s what I found about Dr. {entities.get('doctor_name')}.",
                    f"Details for Dr. {entities.get('doctor_name')} are as follows.",
                    f"This is the information available for Dr. {entities.get('doctor_name')}."
                ])

            if intent == "emergency":
                return random.choice([
                    "This seems like an emergency. Please contact emergency services immediately.",
                    "It looks serious. Please reach out to emergency services right away.",
                    "This could be urgent. Contact emergency help immediately.",
                    "Please seek immediate medical attention.",
                    "This is critical. Call emergency services now."
                ])

        return random.choice([
            "I'm not sure how to help with that.",
            "I didn't quite understand that. Could you rephrase?",
            "Sorry, I’m not able to assist with that right now.",
            "Can you please clarify what you mean?",
            "I’m not sure I got that. Try asking differently."
        ])