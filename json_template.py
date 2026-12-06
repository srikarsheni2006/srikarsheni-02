import llm
import json

model = llm.get_model("groq/openai/gpt-oss-120b")

tickets = [
    ("T1", "I cannot login to my account"),
    ("T2", "I was charged twice"),
    ("T3", "App crashes when uploading a file"),
    ("T4", "Please add dark mode"),
    ("T5", "I want to cancel my subscription")
]

prompt = """
Classify the support ticket.

Return only valid JSON in this format:
{
    "ticket_id": "T1",
    "category": "Billing",
    "priority": "High",
    "reason": "Short explanation"
}

Use one category:
Account Access, Billing, Technical Issue,
Feature Request, Cancellation.
"""

for ticket_id, message in tickets:
    response = model.prompt(
        prompt + f"\nTicket ID: {ticket_id}\nTicket: {message}"
    )

    try:
        result = json.loads(response.text())
        print(json.dumps(result, indent=4))
    except json.JSONDecodeError:
        print("Invalid JSON:", response.text())

    print("-" * 40)