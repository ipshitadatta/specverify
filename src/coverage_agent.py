from groq import Groq
import os
import json
import subprocess

client = Groq(api_key=os.environ["GROQ_API_KEY"])

AGENT_PROMPT = """You are an expert hardware verification engineer.
You are given a functional coverage report showing which test bins were hit and which were missed.
Your job is to write a NEW cocotb test function that targets the MISSED bins.

Rules:
- Return ONLY valid Python/cocotb code, no explanation, no markdown
- The function must be decorated with @cocotb.test()
- Use async/await syntax
- Target specifically the missed coverage bins
- Update the coverage dict at the end of the test

Missed bins: {missed_bins}
Current coverage: {coverage}
"""

def read_coverage(path="output/coverage_report.json") -> dict:
    """Read coverage report."""
    try:
        with open(path) as f:
            return json.load(f)
    except FileNotFoundError:
        return {}

def get_missed_bins(coverage: dict) -> list:
    """Return list of missed coverage bins."""
    return [k for k, v in coverage.items() if not v]

def generate_new_test(missed_bins: list, coverage: dict) -> str:
    """Ask LLM to generate a new test targeting missed bins."""
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": AGENT_PROMPT.format(
                    missed_bins=missed_bins,
                    coverage=coverage
                )
            }
        ]
    )
    raw = response.choices[0].message.content.strip()
    if raw.startswith("```"):
        parts = raw.split("```")
        raw = parts[1]
        if raw.startswith("python"):
            raw = raw[6:]
    return raw

def append_test_to_file(new_test: str, testfile="output/test_i2c.py"):
    """Append generated test to testbench file."""
    with open(testfile, "a") as f:
        f.write("\n\n# === AGENT GENERATED TEST ===\n")
        f.write(new_test)
    print("New test appended to testbench!")

def run_simulation() -> dict:
    """Run make and return updated coverage."""
    try:
        subprocess.run(
            ["make"],
            cwd="output",
            capture_output=True,
            timeout=30  # kill if takes more than 30 seconds
        )
    except subprocess.TimeoutExpired:
        print("⚠️ imulation timed out — skipping this iteration")
    return read_coverage("output/coverage_report.json")

def run_agent_loop(max_iterations=3):
    """Main agentic loop."""
    print("\n🤖 SpecVerify Coverage Agent Starting...\n")

    coverage = read_coverage("output/coverage_report.json")
    if not coverage:
        print("No coverage report found. Run simulation first!")
        return

    for iteration in range(max_iterations):
        missed = get_missed_bins(coverage)
        total = len(coverage)
        hit = total - len(missed)

        print(f"--- Iteration {iteration + 1} ---")
        print(f"Coverage: {hit}/{total} ({100*hit//total}%)")
        print(f"Missed bins: {missed}")

        if not missed:
            print("\n✅ 100% Coverage achieved! Agent stopping.")
            break

        print("Asking LLM to generate targeted test...")
        new_test = generate_new_test(missed, coverage)
        print("Generated test:\n", new_test[:200], "...")

        append_test_to_file(new_test)

        print(" Re-running simulation...")
        coverage = run_simulation()

    print("\n=== FINAL COVERAGE ===")
    for k, v in coverage.items():
        print(f"  {'yes' if v else 'no'} {k}")

if __name__ == "__main__":
    run_agent_loop()
