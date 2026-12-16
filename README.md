<div align="center">

# 📊 Financial Document Analyzer

### *Debug Challenge Solution — Production-Ready Edition*

[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![CrewAI](https://img.shields.io/badge/CrewAI-FF6B35?style=for-the-badge&logo=data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMjQiIGhlaWdodD0iMjQiIHZpZXdCb3g9IjAgMCAyNCAyNCIgZmlsbD0ibm9uZSIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj48Y2lyY2xlIGN4PSIxMiIgY3k9IjEyIiByPSIxMCIgZmlsbD0id2hpdGUiLz48L3N2Zz4=&logoColor=white)](https://www.crewai.com/)
[![LangChain](https://img.shields.io/badge/LangChain-1C3C3C?style=for-the-badge&logo=langchain&logoColor=white)](https://www.langchain.com/)
[![OpenAI](https://img.shields.io/badge/OpenAI-412991?style=for-the-badge&logo=openai&logoColor=white)](https://openai.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)](LICENSE)

---

**A fixed & production-ready financial document analyzer powered by CrewAI agents and FastAPI.**
Upload any financial PDF, ask a question, and receive structured AI-driven insights — including executive summaries, key metrics, risk factors, and investment outlook.

[🚀 Get Started](#-getting-started) · [📖 API Docs](#-api-documentation) · [🐛 Bug Fixes](#-bugs-identified--fixes) · [🔮 Roadmap](#-future-enhancements)


**Live Streamlit App:** [https://pritampalit-official-financial-document-analyzer-deb-app-m3u3wg.streamlit.app/](https://pritampalit-official-financial-document-analyzer-deb-app-m3u3wg.streamlit.app/)
</div>

---

## 📑 Table of Contents

- [🎯 Overview](#-overview)
- [✨ Key Features](#-key-features)
- [🐛 Bugs Identified & Fixes](#-bugs-identified--fixes)
- [🛡️ Prompt Improvements](#️-prompt-improvements)
- [📁 Project Structure](#-project-structure)
- [🚀 Getting Started](#-getting-started)
- [📖 API Documentation](#-api-documentation)
- [📈 Improvements Over Original](#-improvements-over-original)
- [🔮 Future Enhancements](#-future-enhancements)
- [👤 Author](#-author)
- [📄 License](#-license)

---

## 🎯 Overview

This project is a **fixed and production-ready** version of a financial document analyzer system built using **CrewAI** and **FastAPI**.

The original repository contained **deterministic runtime bugs** and **inefficient / unsafe prompts**. This version resolves all issues and dramatically improves prompt reliability, output structure, and safety — transforming a broken prototype into a deployable analysis engine.

> **💡 TL;DR:** Upload a financial PDF → Ask a question → Get structured JSON with executive summary, key metrics, risks & investment outlook.

---

## ✨ Key Features

- 🤖 **Multi-Agent AI Analysis** — Powered by CrewAI's collaborative agent framework
- ⚡ **FastAPI Backend** — High-performance async API with automatic OpenAPI docs
- 📄 **PDF Ingestion** — Robust document loading via LangChain's `PyPDFLoader`
- 🧠 **Structured JSON Output** — Deterministic, schema-consistent responses every time
- 🛡️ **Safe Prompts** — No hallucination, no fabricated URLs, no fake financial advice
- 🔍 **Query-Driven** — Optional user query steers the analysis focus

---

## 🐛 Bugs Identified & Fixes

| # | Bug | Issue | Fix |
|:-:|-----|-------|-----|
| 1 | **Undefined LLM Initialization** | `llm = llm` caused `NameError` at runtime | Properly initialized CrewAI `LLM` instance |
| 2 | **Incorrect Agent Parameter** | Used `tool=` instead of `tools=` | Corrected parameter name to `tools=` |
| 3 | **Malicious / Inefficient Prompts** | Fabricated URLs, contradictions, fake investment advice, hallucinated data | Rewrote prompts to enforce structured JSON, prevent fabrication & follow user query |
| 4 | **PDF Loader Crash** | `Pdf()` was undefined — crashed on any upload | Replaced with `PyPDFLoader` from `langchain-community` |
| 5 | **Uploaded File Ignored** | `file_path` was never passed to Crew kickoff | Properly passed file path so the uploaded document is actually analyzed |
| 6 | **Naming Conflicts** | API function name conflicted with task name | Renamed endpoint function to avoid shadowing |

---

## 🛡️ Prompt Improvements

The updated prompt engineering ensures the system:

| Improvement | Description |
|-------------|-------------|
| 📋 **Structured JSON Output** | Deterministic schema with `summary`, `key_metrics`, `risk_factors`, `investment_outlook`, `confidence_score` |
| 🚫 **No Hallucination** | Responses are strictly grounded in the uploaded document's content |
| 🔗 **No Fake URLs** | Removed fabricated source links and citations |
| 💰 **No Fake Financial Advice** | Eliminated dangerous, unsupported investment recommendations |
| ❓ **Graceful Missing Data** | Returns `"Not Found"` when requested information is absent |
| 📊 **Professional Analysis** | Provides executive summary, key metrics, risks & investment outlook |

---

## 📁 Project Structure

```
financial-document-analyzer-debug/
│
├── 🤖 agents.py              # CrewAI agent definitions & configurations
├── 📋 task.py                 # Task definitions for the analysis crew
├── 🔧 tools.py                # Custom tools (PDF loader, analysis utilities)
├── 🚀 main.py                 # FastAPI application & endpoint logic
├── 📦 requirements.txt        # Python dependencies
├── 🔐 .env.example            # Environment variable template
├── 🙈 .gitignore              # Git ignore rules
└── 📄 TSLA-Q2-2025-Update.pdf # Sample financial document for testing
```

---

## 🚀 Getting Started

### Prerequisites

- Python 3.10+
- An [OpenAI API Key](https://platform.openai.com/api-keys)

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/PritamPalit-official/financial-document-analyzer-debug.git
cd financial-document-analyzer-debug
```

### 2️⃣ Create a Virtual Environment

```bash
python -m venv venv
```

**Activate it:**

```bash
# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Configure Environment Variables

Create a `.env` file in the project root:

```env
OPENAI_API_KEY=your_openai_api_key_here
```

### 5️⃣ Run the Application

```bash
uvicorn main:app --reload
```

🎉 The API is now live at **http://127.0.0.1:8000** — visit **http://127.0.0.1:8000/docs** for the interactive Swagger UI.

---

## 📖 API Documentation

### `POST /analyze`

Upload a financial PDF and receive structured AI analysis.

#### Request — Form Data

| Field | Type | Required | Description |
|-------|------|:--------:|-------------|
| `file` | PDF | ✅ | Financial document to analyze |
| `query` | string | ❌ | Optional query to focus the analysis |

#### Example Request

```bash
curl -X POST "http://127.0.0.1:8000/analyze" \
  -F "file=@TSLA-Q2-2025-Update.pdf" \
  -F "query=Analyze revenue trends"
```

#### Success Response

```json
{
  "status": "success",
  "query": "Analyze revenue trends",
  "analysis": {
    "summary": "...",
    "key_metrics": { "...": "..." },
    "risk_factors": ["..."],
    "investment_outlook": "...",
    "confidence_score": "..."
  },
  "file_processed": "TSLA-Q2-2025-Update.pdf"
}
```

---

## 📈 Improvements Over Original

| Area | What Changed |
|------|-------------|
| 🛡️ **Prompt Safety** | Removed unsafe prompt engineering that encouraged hallucination |
| 📋 **Output Format** | Added deterministic structured JSON output schema |
| 🐛 **Runtime Stability** | Fixed all crashes — LLM init, PDF loader, parameter typos |
| 📄 **File Handling** | Ensured uploaded files are actually read and analyzed |
| ⚠️ **Error Handling** | Added robust error handling in PDF loader pipeline |
| 🏗️ **Architecture** | Cleaned codebase and removed unused agents |

---

## 🔮 Future Enhancements

| Feature | Description |
|---------|-------------|
| 🗄️ **Database Integration** | Store analysis history for auditing & retrieval |
| ⚙️ **Queue Worker Model** | Handle concurrent requests via background task queues |
| 📝 **Logging & Monitoring** | Structured logging and health-check endpoints |
| 🔒 **Authentication Layer** | API key / OAuth2 authentication for secure access |

---

## 👤 Author

<div align="center">

**Pritam Palit**
*Electronics & Communication Engineering Graduate*
*Specializing in Data Analytics, Statistics & Business Intelligence*

[![GitHub](https://img.shields.io/badge/GitHub-PritamPalit--official-181717?style=for-the-badge&logo=github)](https://github.com/PritamPalit-official)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Pritam_Palit-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/pritam-palit-77b2071b4/)

</div>

---

## 📄 License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.

---

<div align="center">

**⭐ If you found this project useful, consider giving it a star! ⭐**

*Built with ❤️ using CrewAI, FastAPI & LangChain*

</div>
