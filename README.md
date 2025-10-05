# 🧠 UX-AGENTS

**UX-AGENTS** is a modular, open-source system of local AI agents that automate the core stages of user experience (UX) research — from defining goals to generating insights and reports.

Running fully on **Python** and **Ollama**, UX-AGENTS enables a **privacy-first**, **offline-capable** UX research workflow powered by local large language models (LLMs).

---

## 🚀 Overview

UX-AGENTS consists of a small set of specialized AI agents that collaborate to simulate the UX research process:

| Agent | Role |
|--------|------|
| **GoalAgent** | Extracts and structures business or stakeholder goals |
| **SegmentAgent** | Clusters and describes user segments from local data (CSV, JSON) |
| **MethodAgent** | Recommends research methods based on goals and context |
| **AnalysisAgent** | Analyzes survey data or transcripts and identifies insights |
| **ReportAgent** | Generates personas, summaries, and research reports |

Each agent runs locally using your chosen Ollama model (e.g., `llama3`, `mistral`, `phi3`), coordinated through a lightweight multi-agent framework like **CrewAI** or **LangGraph**.

---

## 🧩 Key Features

- 🔒 **100% Local** — Runs entirely with Ollama, no external APIs or data sharing  
- 🧠 **Agent Collaboration** — Each agent performs a defined UX research task  
- 📊 **Data-Driven** — Uses `pandas` and `scikit-learn` for segmentation and clustering  
- 🪶 **Flexible Models** — Swap between open models like Llama 3, Mistral, Phi-3, or Gemma  
- 🧾 **Automated Reporting** — Generates structured insights, personas, and recommendations  
- 💻 **Optional UI** — Streamlit or Gradio dashboard for visualization and data upload  

---

## 🛠️ Tech Stack

- **Python 3.10+**
- **Ollama** (local LLM server)
- **CrewAI** or **LangGraph** (agent orchestration)
- **LangChain**
- **ChromaDB** (local vector memory)
- **pandas**, **scikit-learn** (data processing)
- **Streamlit** or **Gradio** (optional front-end)

---

## ⚙️ Installation

```bash
# 1. Clone the repository
git clone https://github.com/yourusername/ux-agents.git
cd ux-agents

# 2. Create a virtual environment
python -m venv venv
source venv/bin/activate  # (Windows: .\venv\Scripts\activate)

# 3. Install dependencies
pip install -r requirements.txt

# 4. Install and start Ollama
brew install ollama           # macOS
ollama pull llama3            # or mistral / phi3
ollama serve                  # runs on localhost:11434
