
def build_prompt(question, retrieved_policy):
    return f"""
You are a customer care assistant.
Use ONLY the policy information below.
Do not invent facts or make unsupported promises.
If the policy does not contain the answer, say:
"I do not have enough information to answer this question."

POLICY:
{retrieved_policy}

CUSTOMER QUESTION:
{question}

Give a short, polite and clear answer.
"""

def mock_llm(prompt, policy):
    return (
        "Thank you for contacting customer care. "
        "Based on our policy, please note:\n\n"
        + policy
    )
