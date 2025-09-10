import spacy
import re

class PIIDetector:
    def __init__(self):
        self.nlp = spacy.load("en_core_web_sm")

    def detect(self, text):
        doc = self.nlp(text)
        entities = []

        # Named Entity Recognition
        for ent in doc.ents:
            if ent.label_ in ["PERSON", "GPE", "ORG", "DATE"]:
                entities.append({"text": ent.text, "label": ent.label_})

        # Regex for phone/email
        phone_pattern = re.compile(r"\+?\d[\d\s-]{8,}\d")
        email_pattern = re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b")

        for match in phone_pattern.findall(text):
            entities.append({"text": match, "label": "PHONE"})

        for match in email_pattern.findall(text):
            entities.append({"text": match, "label": "EMAIL"})

        return entities
