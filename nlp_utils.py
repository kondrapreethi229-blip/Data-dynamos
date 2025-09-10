# backend/nlp_utils.py

from transformers import pipeline

# Load a pre-trained NER pipeline
nlp = pipeline("ner", model="dslim/bert-base-NER")

def extract_drug_info(text):
    entities = nlp(text)
    drugs = [e['word'] for e in entities if e['entity'].startswith("B-")]
    return drugs
