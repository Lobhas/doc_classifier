import os
from openai import OpenAI

PERPLEXITY_API_KEY = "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"

client = OpenAI(
    api_key=PERPLEXITY_API_KEY,
    base_url="https://api.perplexity.ai"
)

def extract_metadata_llm(text):
    prompt = (
        "Extract as much metadata, summary, and key facts from the following document as possible. "
        "Return the answer as clearly structured JSON, including detected document type, top fields, and key entities.\n\n"
        f"Document:\n{text}\n"
    )
    content = get_llm_response(prompt)
    return content

def get_llm_response(prompt):
    response = client.chat.completions.create(
        model="sonar-pro",
        messages=[
            {"role": "system", "content": "You are a skilled document understanding assistant."},
            {"role": "user", "content": prompt}
        ]
    )
    return response.choices[0].message.content
