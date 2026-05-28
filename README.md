# SpecVerify 🔍

**Agentic AI-Powered Design Verification Assistant**

SpecVerify is an autonomous verification agent that takes a natural language 
microarchitecture specification and automatically generates SystemVerilog 
Assertions (SVA), cocotb testbenches, runs RTL simulation, and tracks 
functional coverage.

## 🏗️ Architecture
NL Spec → [LLM Parser] → Structured JSON
↓
[SVA Generator] → .sv assertions
↓
[Cocotb Tests] → Verilator simulation
↓
[Coverage Report] → 100% bins hit
## 🚀 What It Does

- **Layer 1 — Spec Parser:** Extracts signals, properties, and protocols from plain English specs using LLM
- **Layer 2 — SVA Generator:** Generates valid SystemVerilog Assertions automatically
- **Layer 3 — Simulation:** Runs cocotb + Verilator simulation and tracks functional coverage

## 📊 Results

- ✅ 3/3 tests passed
- ✅ 5/5 coverage bins hit (100%)
- ✅ Auto-generated SVA assertions validated against RTL

## 🛠️ Tech Stack

- Python, Groq LLM API (llama-3.3-70b)
- SystemVerilog, cocotb, Verilator 5.036
- RISC-V open-source RTL (picorv32)

## 🔧 Setup

```bash
git clone https://github.com/ipshitadatta/specverify
cd specverify
python3.12 -m venv venv
source venv/bin/activate
pip install anthropic cocotb pytest groq
export GROQ_API_KEY="your-key-here"
```

## 🏃 Run

```bash
# Parse a spec
python src/spec_parser.py

# Generate SVA assertions  
python src/assertion_gen.py

# Run simulation
cd output && make
```

## 👩‍💻 Author

Ipshita Datta — MS Computer Engineering, NC State University
