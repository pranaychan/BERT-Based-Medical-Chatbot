import spacy #for entity extraction
import re #hardcoded entity extraction, fallback

nlp = spacy.load("en_core_web_sm") #nlp object for entity extraction

time_pattern = r"\b\d{1,2} ?(am|pm)\b" #any time pattern with or without space

doctor_list = [
    "ravi","sanjay","aditya","arjun","vikram","rahul","rohit","amit","karan","deepak",
    "suresh","mahesh","naveen","kiran","manoj","ajay","vijay","harish","pradeep","anil",
    "sunil","ramesh","gopal","shyam","tarun","varun","sachin","dev","raj","alok"
]

symptom_list = [
    "fever","cold","cough","headache","body pain","fatigue","nausea","vomiting","diarrhea","dizziness",
    "sore throat","runny nose","chills","sweating","chest pain","shortness of breath","back pain","joint pain","rash","itching",
    "loss of appetite","weight loss","weight gain","anxiety","depression","insomnia","blurred vision","ear pain","abdominal pain","constipation"
]

medicine_list = [
    "paracetamol","ibuprofen","aspirin","acetaminophen","amoxicillin","azithromycin","cetirizine","loratadine","metformin","omeprazole",
    "pantoprazole","ranitidine","dolo","crocin","combiflam","calpol","augmentin","allegra","benadryl","vicks",
    "disprin","brufen","sinarest","napa","tylenol","zinc","vitamin c","insulin","atorvastatin","amlodipine"
]

dates = ["today", "tomorrow", "monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday"]

def extract_entities(text):
    doc = nlp(text) #processed text

    entities = {}

    for ent in doc.ents:
        if ent.label_ == "DATE":
            entities["date"] = ent.text 
        elif ent.label_ == "TIME":
            entities["time"] = ent.text

    symptoms_found = []

    for token in doc:
        if token.text.lower() in doctor_list:
            entities["doctor_name"] = token.text
        if token.text.lower() in symptom_list:
            symptoms_found.append(token.text)
        if token.text.lower() in medicine_list:  # FIXED
            entities["medicine_name"] = token.text

    if symptoms_found:
        entities["symptoms"] = symptoms_found

    match = re.search(time_pattern, text.lower()) #search text for pattern
    if match:
        entities["time"] = match.group()

    for date in dates:
        if date in text.lower():
            entities["date"] = date 

    return entities