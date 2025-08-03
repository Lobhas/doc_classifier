from transformers import pipeline

classifier = pipeline("zero-shot-classification", model="facebook/bart-large-mnli")

CANDIDATE_CLASSES = [
    "Invoice",
    "Job Offer Letter",
    "Medical Prescription",
    "Legal Contract",
    "Purchase Order",
    "Authorization Letter",
    "ECG Report",
    "Annual Return Filing"
]

def classify_document(text):
    result = classifier(text, CANDIDATE_CLASSES)
    label = result["labels"][0]
    score = result["scores"][0]
    return label, float(score)
