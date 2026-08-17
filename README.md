# Follow-Up & Return-Timing Prototype

A small prototype exploring one specific problem inside Sojo's product loop
(as described on metryai.com): **Visit completed → Return timing identified →
Follow-up prepared → Next visit booked.**

I built this because it's the part of the AI Intern role I found most
interesting to actually try to solve, not because I know how Sojo's
production system works internally.

## The problem

Given a client who just finished a service, decide:
1. **When** to reach out to them again
2. **What** to say, in a way that feels personal instead of templated

## Approach (kept intentionally simple)

- **Timing (`timing_engine.py`)**: starts from a service-type average
  interval (e.g. haircuts ~35 days, color ~49 days), but uses the client's
  own visit history instead once there are 2+ past visits of that service -
  people deviate a lot from averages. Suggests contacting them a few days
  before they're actually "due."
- **Message (`message_generator.py`)**: passes the client's real visit
  history and notes to a locally-running LLM via [Ollama](https://ollama.com),
  and asks for a short, specific, non-templated follow-up message in the
  client's language (EN/JP/ZH supported in the mock data). Runs entirely
  on-device, no API key or external calls required.
- **Demo (`app.py`)**: a Streamlit UI to pick a client and see both outputs.

## What this is NOT

- Not connected to any real Sojo/Metry AI data or systems - the client
  data in `data/clients.json` is entirely made up.
- The timing model is rule-based, not learned. A production version would
  need real booking data to learn actual return patterns per service,
  per client segment, and per region.
- No handling yet for: no-show risk, message frequency capping across
  channels, cold-start clients with zero history, or actual SMS/LINE/WhatsApp
  delivery.

Those are exactly the parts I'd be curious to dig into with the team.

## Running it

```bash
# 1. Install Ollama (https://ollama.com) and pull a model once:
ollama pull llama3.1

# 2. Install Python deps and run
pip install -r requirements.txt
streamlit run app.py
```

## Why this problem specifically

Sojo's own homepage states the loop this prototype explores, and ties it to
concrete numbers (roughly 15% more inquiries converting to visits, 5-8 hours
saved per week). That made it a clear, well-defined problem to prototype
against in a short amount of time.
