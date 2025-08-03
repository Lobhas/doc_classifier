import os
import glob
from utils import extract_document_text
from classify import classify_document
from extract import extract_metadata
from extract_llm import extract_metadata_llm


def process_document(path):
    print(f"Processing: {path}")
    text = extract_document_text(path)
    doc_type, score = classify_document(text)
    legacy_metadata = extract_metadata(doc_type, text)  # your old regex/spacy version
    llm_metadata = extract_metadata_llm(text)  # new advanced method
    metadata = {**legacy_metadata, "llm_extraction": llm_metadata}
    #metadata = extract_metadata_llm(text)
    #metadata = extract_metadata(doc_type, text)
    return {
        "filename": os.path.basename(path),
        "classified_type": doc_type,
        "classification_score": score,
        "metadata": metadata,
        "sample_text": text[:350],
    }

if __name__ == "__main__":
    files = glob.glob("sample_docs/bill1.pdf")
    results = [process_document(f) for f in files]
    from pprint import pprint
    pprint(results)
