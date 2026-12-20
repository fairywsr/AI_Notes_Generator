
import requests
import json


def generate_summary(document_text):

    url = "http://localhost:11434/api/generate"

    prompt = f"""
    Read the following document carefully.

    Generate a short and clear summary of this document.
    Include only the important points.

    Document:
    {document_text}
    """

    payload = {
        "model": "llama3.2",
        "prompt": prompt,
        "stream": False
    }

    response = requests.post(url, json=payload, timeout=180)
    response.raise_for_status()

    result = response.json()

    return result["response"]


def generate_mcqs(document_text):

    url = "http://localhost:11434/api/generate"

    prompt = f"""
    Read the following document and generate exactly 10 MCQs.

    Rules:
    1. Generate exactly 10 questions.
    2. Each question must have exactly 4 options.
    3. Options must be A, B, C, and D.
    4. Each question must have only one correct answer.
    5. Questions must be based only on the document.
    6. Return valid JSON only.

    Required JSON structure:

    {{
        "mcqs": [
            {{
                "question": "Question here?",
                "options": {{
                    "A": "Option 1",
                    "B": "Option 2",
                    "C": "Option 3",
                    "D": "Option 4"
                }},
                "correct_answer": "A"
            }}
        ]
    }}

    Document:
    {document_text}
    """

    payload = {
        "model": "llama3.2",
        "prompt": prompt,
        "stream": False,
        "format": "json"
    }

    for attempt in range(3):

        response = requests.post(url, json=payload, timeout=180)
        response.raise_for_status()

        result = response.json()
        mcqs = json.loads(result["response"])

        if len(mcqs["mcqs"]) == 10:
            return mcqs

        print(
            f"Attempt {attempt + 1}: "
            f"Received {len(mcqs['mcqs'])} MCQs. Retrying..."
        )

        prompt += """
        IMPORTANT: Generate exactly 10 MCQs.
        Do not return fewer than 10 questions.
        """

        payload["prompt"] = prompt

    raise ValueError("Could not generate exactly 10 MCQs after 3 attempts.")
