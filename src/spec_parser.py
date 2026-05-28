from groq import Groq
import os
import json

client = Groq(api_key=os.environ["GROQ_API_KEY"])

SYSTEM_PROMPT = """You are an expert hardware verification engineer.
Given a natural language microarchitecture specification, extract the following
and return ONLY valid JSON, no markdown, no explanation:

{
  "module_name": "name of the hardware module",
  "signals": [
    {"name": "signal_name", "width": 1, "direction": "input/output", "description": "..."}
  ],
  "properties": [
    {"id": "P1", "description": "...", "type": "safety/liveness", "signals_involved": ["..."]}
  ],
  "protocols": [
    {"name": "...", "description": "..."}
  ]
}"""

def parse_spec(natural_language_spec: str) -> dict:
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": "Spec:\n" + natural_language_spec}
        ]
    )

    raw = response.choices[0].message.content.strip()

    if raw.startswith("```"):
        raw = raw.split("```")[1]
        if raw.startswith("json"):
            raw = raw[4:]

    parsed = json.loads(raw)
    return parsed


if __name__ == "__main__":
    test_spec = """
    The I2C controller has a clock signal scl and data signal sda, both bidirectional.
    It has a start condition when sda goes low while scl is high.
    It has a stop condition when sda goes high while scl is high.
    The module should never drive both scl and sda low simultaneously.
    Data is only transferred when scl is low.
    """

    result = parse_spec(test_spec)
    print(json.dumps(result, indent=2))
