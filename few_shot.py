import llm

model = llm.get_model("groq/openai/gpt-oss-120b")

tickets = [
    "I cannot login to my account",
    "I was charged twice",
    "App crashes when uploading a file",
    "Please add dark mode",
    "I want to cancel my subscription"
]

prompt = """
You are a support ticket classifier.

Examples:

Ticket: I cannot login.
Category: Account Access

Ticket: I was charged twice.
Category: Billing

Ticket: The app crashes.
Category: Technical Issue

Ticket: Please add dark mode.
Category: Feature Request

Ticket: I want to cancel.
Category: Cancellation

Classify the following ticket into one category:
Account Access, Billing, Technical Issue,
Feature Request, Cancellation.

Return only the category name.
"""

for ticket in tickets:
    response = model.prompt(
        prompt + "\nTicket: " + ticket
    )
    print("Ticket:", ticket)
    print("Prediction:", response.text())
    print("-" * 40)