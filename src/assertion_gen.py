from groq import Groq
import os
import json

client = Groq(api_key=os.environ["GROQ_API_KEY"])

SYSTEM_PROMPT = """You are an expert SystemVerilog verification engineer.
Given a structured JSON spec of a hardware module, generate SystemVerilog Assertions (SVA).

Rules:
- Generate one SVA property for each property in the JSON
- Use proper SVA syntax with property and assert directives
- Include a module wrapper with correct signal declarations
- Add a clock and reset signal
- Return ONLY valid SystemVerilog code, no explanation, no markdown

Example output format:
module i2c_assertions(
    input logic clk,
    input logic rst_n,
    input logic scl,
    input logic sda
);

    // Property P1: description
    property p1_name;
        @(posedge clk) disable iff (!rst_n)
        // assertion logic here
    endproperty
    assert property(p1_name) else $error("P1 violated!");

endmodule
"""

def generate_assertions(parsed_spec: dict) -> str:
    """Takes parsed spec JSON and returns SVA assertions as a string."""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": "Generate SVA for this spec:\n" + json.dumps(parsed_spec, indent=2)}
        ]
    )

    raw = response.choices[0].message.content.strip()

    # Clean markdown if present
    if raw.startswith("```"):
        parts = raw.split("```")
        raw = parts[1]
        if raw.startswith("systemverilog") or raw.startswith("verilog"):
            raw = raw.split("\n", 1)[1]

    return raw


def save_assertions(sva_code: str, output_path: str):
    """Save generated SVA to a file."""
    with open(output_path, "w") as f:
        f.write(sva_code)
    print(f"SVA saved to {output_path}")


if __name__ == "__main__":
    # Use the same test spec as parser
    test_spec = {
        "module_name": "I2C Controller",
        "signals": [
            {"name": "scl", "width": 1, "direction": "input/output", "description": "clock signal"},
            {"name": "sda", "width": 1, "direction": "input/output", "description": "data signal"}
        ],
        "properties": [
            {
                "id": "P1",
                "description": "never drive both scl and sda low simultaneously",
                "type": "safety",
                "signals_involved": ["scl", "sda"]
            },
            {
                "id": "P2",
                "description": "data is only transferred when scl is low",
                "type": "safety",
                "signals_involved": ["scl", "sda"]
            }
        ],
        "protocols": [
            {"name": "I2C Protocol", "description": "communication protocol using start and stop conditions"}
        ]
    }

    sva = generate_assertions(test_spec)
    print(sva)
    save_assertions(sva, "output/i2c_assertions.sv")
