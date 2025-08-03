import spacy
import re

nlp = spacy.load("en_core_web_sm")

def get_entities(text):
    doc = nlp(text)
    entities = [{"text": ent.text, "label": ent.label_} for ent in doc.ents]
    return entities

def extract_metadata(doc_type, text):
    metadata = { "entities_spacy": get_entities(text) }

    # Rule-based extraction for selected types
    if doc_type == "Invoice":
        invoice_match = re.search(r"Invoice[\s#]*([A-Za-z0-9\-]+)", text)
        amount_match = re.search(r"Total Amount:?\s*\₹?(\d[\d,]*)", text)
        metadata.update({
            "Invoice Number": invoice_match.group(1) if invoice_match else None,
            "Total Amount": amount_match.group(1) if amount_match else None,
        })
    elif doc_type == "Authorization Letter":
        auth_match = re.search(r"authorize ([\w\s]+) to", text, re.IGNORECASE)
        metadata["Authorized Party"] = auth_match.group(1).strip() if auth_match else None
    elif doc_type == "ECG Report":
        patient_match = re.search(r"(Name|Patient Name)[:\s]+([A-Z\s]+)", text, re.IGNORECASE)
        rate_match = re.search(r"(Heart Rate|Rate)[:\s]+(\d+)[\s]*bpm", text, re.IGNORECASE)
        diagnosis_match = re.search(r"(Diagnosis|Interpretation|Findings)[:]?([\s\S]{0,100})", text, re.IGNORECASE)
        if patient_match:
            metadata["Patient Name"] = patient_match.group(2).strip()
        if rate_match:
            metadata["Heart Rate"] = rate_match.group(2)
        if diagnosis_match:
            metadata["Diagnosis"] = diagnosis_match.group(2).strip()
    elif doc_type == "Annual Return Filing":
        company_match = re.search(r"Name of the company\s*([A-Z\s]+)", text, re.IGNORECASE)
        cin_match = re.search(r"Corporate Identification Number \(CIN\).*\n([\w\d]+)", text)
        fy_match = re.search(r"Financial year From (\d{2}/\d{2}/\d{4})\s*To (\d{2}/\d{2}/\d{4})", text)
        agm_match = re.search(r"\(a\) If yes, date of AGM\s*([\d/]+)", text)
        metadata.update({
            "Company Name": company_match.group(1).strip() if company_match else None,
            "CIN": cin_match.group(1).strip() if cin_match else None,
            "Financial Year": f"{fy_match.group(1)} to {fy_match.group(2)}" if fy_match else None,
            "AGM Date": agm_match.group(1) if agm_match else None,
        })
    # Add other types as needed
    return metadata
