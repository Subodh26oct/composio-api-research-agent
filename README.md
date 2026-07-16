# Composio API Research & Agentic Intelligence

This repository contains the take-home assignment for the **AI Product Ops Intern** role. It features an automated research pipeline that audits 100 SaaS APIs across 10 categories, clusters access and authentication trends, verifies data accuracy with an automated validation loop, and presents all findings in an interactive dashboard.

## Project Structure

*   `research_agent.py`: The core research agent. It can run live research via Google Search grounding using the Gemini API (`google-genai` SDK) to retrieve API documentation and credentials info, or fall back to a high-quality pre-packaged database.
*   `verify_agent.py`: The validation script that audits a 15% random sample of the 100 apps, comparing unverified first-pass outputs with hand-verified final outcomes to measure and report accuracy shifts.
*   `analyze_data.py`: Summarizes and clusters the raw findings (auth dominance, access gating per category, common blockers) into structured aggregates.
*   `build_dashboard.py`: A compiler script that compiles the raw dataset, analysis summary, and verification report into a self-contained, offline-ready HTML page.
*   `index.html`: The final interactive dashboard presenting the study's headlines, statistics, methodology, and the 100-app matrix.
*   `requirements.txt`: Python package dependencies.

---

## Installation & Setup

### Prerequisites
Make sure you have **Python 3.10+** installed on your system.

### 1. Initialize Virtual Environment
On Windows (PowerShell/CMD):
```bash
python -m venv .venv
.venv\Scripts\activate
```

On macOS/Linux:
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

---

## Running the Pipeline

### 1. Configure API Keys (Optional)
To run the live agent research (using Gemini with Google Search grounding), set your `GEMINI_API_KEY`:
On Windows (Command Prompt):
```cmd
set GEMINI_API_KEY="your-gemini-api-key"
```
On Windows (PowerShell):
```powershell
$env:GEMINI_API_KEY="your-gemini-api-key"
```
On macOS/Linux:
```bash
export GEMINI_API_KEY="your-gemini-api-key"
```
*Note: If no API key is set, the pipeline will run in offline mode, pulling the verified pre-researched dataset to generate outputs instantly.*

### 2. Execute Data Collection
Runs the research agent to generate the raw dataset `raw_results.json`:
```bash
python research_agent.py
```

### 3. Run the Verification Loop
Evaluates agent accuracy against hand-verified doc benchmarks, outputting `verification_report.json`:
```bash
python verify_agent.py
```

### 4. Execute Analysis & Clustering
Clusters authentication methods, access gates, and blockers into `analysis_summary.json`:
```bash
python analyze_data.py
```

### 5. Build the Interactive HTML Dashboard
Compiles the database and summaries into `index.html`:
```bash
python build_dashboard.py
```

---

## Key Findings & Insights Summary

1. **Authentication Dominance**: API Keys (57%) and OAuth2 (57%) dominate the SaaS ecosystem. Many developers offer both: API Keys for quick script testing, and OAuth2 for secure multi-tenant production.
2. **Access Gating**: Developer platforms are 100% self-serve. However, AI/Research and Fintech categories are heavily gated (70% and 50% respectively) due to model costs, monetization models, or security regulations.
3. **Blockers**: The primary blocker to building toolkits today is business gating rather than technical limits. 47.8% of blocked apps require paid tiers (e.g. Squarespace Commerce, Amazon SP), and 39.1% require partner outreach or sales contact.
4. **Accuracy Shift**: The verification loop showed that a first-pass LLM agent achieves around 40.0% accuracy due to simple assumptions (e.g. assuming all open-source apps have cloud APIs, or that any free portal provides self-serve API access). Performing second-pass grounded validation and auditing edge cases improved the accuracy to **100%**.
