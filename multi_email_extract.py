
import requests
import json

# ---------------------------------------
# STEP 1: Sample emails
# ---------------------------------------

emails = [
    {
        "email_id": "Email 1",
        "content": """
        The division completed integration of 12 institutions.
        Integration of another 8 institutions is in progress.
        Two institutions reported technical difficulties.
        """
    },
    {
        "email_id": "Email 2",
        "content": """
        Database monitoring was conducted regularly during November.
        Three software bugs were resolved.
        A training programme was conducted for 25 officials.
        """
    }
]


# ---------------------------------------
# STEP 2: Create an empty consolidated result
# ---------------------------------------

consolidated_data = {
    "achievements": [],
    "ongoing_activities": [],
    "bottlenecks": []
}


# ---------------------------------------
# STEP 3: Process each email individually
# ---------------------------------------

for email in emails:

    print("\nProcessing:", email["email_id"])


    prompt = f"""
        You are an information extraction assistant. Your task is to extract project activities from emails and classify them into three categories.

        Read the email content and extract all relevant information.

        ### CLASSIFICATION RULES

        **1. ACHIEVEMENTS**

        Include activities that have been completed successfully during the reporting period.

        Examples:
        - Integration of 12 institutions completed.
        - Three software bugs resolved.
        - Training conducted for 25 officials.
        - Report submitted.
        - System implemented successfully.

        **2. ONGOING_ACTIVITIES**

        Include activities that are currently in progress or are recurring in nature.

        Examples:
        - Integration of 8 institutions is in progress.
        - Database monitoring conducted regularly.
        - Monthly performance reviews.
        - System maintenance activities continuing.
        - Implementation is underway.

        IMPORTANT: Regular or recurring activities must ALWAYS be classified as ongoing_activities, even when words such as "conducted", "performed" or "carried out" are used.

        **3. BOTTLENECKS**

        Include problems, difficulties, delays, risks, dependencies, pending approvals and other constraints.

        Examples:
        - Technical difficulties reported by two institutions.
        - Delay in receiving approval.
        - Server connectivity issues.
        - Pending data submission.

        ### IMPORTANT INSTRUCTIONS

        1. Extract every distinct activity, achievement and bottleneck.
        2. Classify each activity into ONLY ONE category.
        3. Never duplicate an activity across categories.
        4. Completed one-time activities belong to achievements.
        5. Activities currently in progress belong to ongoing_activities.
        6. Recurring activities belong to ongoing_activities.
        7. Problems and difficulties belong to bottlenecks.
        8. Do not classify an activity based only on keywords. Understand the complete sentence.
        9. Preserve all numbers, dates, names and quantities exactly as mentioned.
        10. Do not combine separate activities into one entry.
        11. Do not invent, assume or add information.
        12. Return only valid JSON. Do not include explanations or Markdown.

        
        EMAIL CONTENT:
        {email["content"]}

        # OUTPUT FORMAT:

        {{
            "achievements": [],
            "ongoing_activities": [],
            "bottlenecks": []
        }}
        """

    # Send email content to Ollama

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "qwen2.5:1.5b",
            "prompt": prompt,
            "stream": False,
            "format": "json"
        },
        timeout=120
    )

    response.raise_for_status()

    # Convert model response into Python dictionary

    result = response.json()

    extracted_data = json.loads(result["response"])

    # Add extracted information to consolidated result

    for category in consolidated_data:

        consolidated_data[category].extend(
            extracted_data.get(category, [])
        )

    print("Extraction completed:", email["email_id"])


# ---------------------------------------
# STEP 4: Display consolidated information
# ---------------------------------------

print("\n========== CONSOLIDATED REPORT DATA ==========\n")

print(json.dumps(consolidated_data, indent=4))
