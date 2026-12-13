from click import prompt
import requests
import json

#Step1 1: Open an email and extract the content


email_content = """
The division completed integration of 12 institutions
during November 2026.

Integration of another 8 institutions is currently
in progress.

Two institutions have reported technical difficulties.
"""

prompt = f"""
Read the following information:

{email_content}

Extract the information into these three categories:

- achievements: Activities already completed.
- ongoing_activities: Activities currently in progress.
- bottlenecks: Problems or difficulties reported.

Do not omit any information.
Do not invent information.

Return JSON only in this format:

{{
    "achievements": [
        "Completed activities"
    ],
    "ongoing_activities": [
        "Activities in progress"
    ],
    "bottlenecks": [
        "Problems reported"
    ]
}}
"""

#Step 1: Integrating the Qwen-2.5 API for generating responses
response = requests.post(
    "http://localhost:11434/api/generate",
    json={
        "model": "qwen2.5:1.5b",
        "prompt": prompt,
        "stream": False,
        "format": "json"
    }
)

result = response.json()

extracted_data = json.loads(result["response"])

print(json.dumps(extracted_data, indent=4))


#print(result["response"])

#Step 2: 