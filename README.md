# PharmaGenic AI: Autonomous Molecule Repurposing System 🧬

**Team:** onkarpathrikar2004  
**Track:** Challenge I - Pharmaceuticals (Value-Added Product Innovation)

## 📖 Project Overview
PharmaGenic AI is an Agentic AI orchestration platform designed to reduce pharmaceutical repurposing research time from months to minutes. It utilizes a multi-agent architecture to autonomously query market data, patent landscapes, and clinical trial databases.

## 🚀 Key Features
- **Master Orchestrator:** Decomposes user queries into sub-tasks.
- **Worker Agents:**
  - `IQVIA Agent`: Analyzes market size and CAGR.
  - `Patent Agent`: Checks USPTO for FTO (Freedom to Operate).
  - `Clinical Agent`: Identifies failed trials suitable for repurposing.
- **Feasibility Engine:** Calculates a "Success Score" based on aggregated data.

## 🛠️ Tech Stack
- **Frontend:** Streamlit (Python)
- **Visualization:** Plotly Interactive Charts
- **Simulation Logic:** Python (Prototype Demo)

## 💻 How to Run Locally
1. Clone the repository:
   ```bash
   git clone [https://github.com/onkarpathrikar2004/PharmaGenic-AI.git](https://github.com/onkarpathrikar2004/PharmaGenic-AI.git)