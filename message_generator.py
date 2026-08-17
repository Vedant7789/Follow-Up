"""
Generates a short, personalized follow-up message for a client,
grounded in their actual visit history and preferences - not a template.

Uses Ollama (local model) instead of a hosted API - no API key needed,
runs entirely on your machine. Install: https://ollama.com
Then pull a model once: `ollama pull llama3.1`
"""

import ollama

OLLAMA_MODEL = "llama3.1"  # change to whatever model you've pulled locally

LANGUAGE_NAMES = {"en": "English", "jp": "Japanese", "zh": "Traditional Chinese"}


def build_prompt(client: dict, timing: dict) -> str:
    last_visit = client["visits"][-1]
    history_lines = "\n".join(
        f"- {v['date']}: {v['service']} with {v['staff']}. Notes: {v['notes']}"
        for v in client["visits"]
    )
    language = "English"

    return f"""You are writing a short follow-up message on behalf of a beauty salon,
to a returning client, to gently invite them to book their next appointment.

Client: {client['name']}
Preferred staff: {client['preferred_staff']}
Visit history:
{history_lines}

Their last visit was a {last_visit['service']} on {last_visit['date']}.
Based on their pattern, they're likely due again around {timing['predicted_due_date']}.

Write ONE short message (2-3 sentences max) in {language} that:
- Feels personal, not templated - reference something specific from their notes or history
- Mentions their preferred staff member if natural
- Gently suggests booking again, without being pushy or discount-driven
- Sounds like a real person from the salon wrote it, not a bot

Return only the message text, nothing else."""


def generate_followup_message(client: dict, timing: dict) -> str:
    prompt = build_prompt(client, timing)
    response = ollama.chat(
        model=OLLAMA_MODEL,
        messages=[{"role": "user", "content": prompt}],
    )
    return response["message"]["content"].strip()