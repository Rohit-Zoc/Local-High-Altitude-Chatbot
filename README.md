# 🏔️ High-Altitude Knowledge Bot

A local RAG-based chatbot specialized in high-altitude knowledge. Ask questions about altitude sickness, acclimatization, mountaineering, physiology at altitude, and more. Runs entirely on your machine with **Ollama** — no API keys or cloud required.

![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

## ✨ Features

- **Local & Private** — Runs entirely on your machine with Ollama; no data leaves your computer
- **High-Altitude Specialized** — Knowledge base on AMS, HACE, HAPE, acclimatization, gear, and more
- **RAG-Powered** — Retrieval-Augmented Generation for accurate, context-aware answers
- **Streamlit Dashboard** — Clean web interface with question input and answer display

## 📁 Project Structure

```
Local_bot/
├── app/
│   └── streamlit_app.py      # Streamlit dashboard
├── src/
│   ├── __init__.py
│   ├── config.py             # Configuration
│   ├── vectorstore.py        # Chroma vector store & embeddings
│   └── chain.py              # RAG chain for Q&A
├── data/
│   └── high_altitude_knowledge.csv   # Knowledge base
├── requirements.txt
├── README.md
└── LICENSE
```

## Prerequisites

1. **Python 3.10+**
2. **Ollama** — [Install from ollama.ai](https://ollama.ai)
3. **Ollama models** — Pull before first run:

```bash
ollama pull llama3.1:latest
ollama pull mxbai-embed-large
```

## 🚀 Quick Start

### 1. Clone the repository

```bash
git clone https://github.com/RohitZoc/High-Altitude-Knowledge-Bot.git
cd High-Altitude-Knowledge-Bot
```

### 2. Create virtual environment

**Windows (PowerShell):**
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**Linux / macOS:**
```bash
python -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the app

Ensure Ollama is running, then:

```bash
streamlit run app/streamlit_app.py
```

The app opens in your browser at `http://localhost:8501`.

## 📖 Usage

1. Start **Ollama** (if not already running)
2. Launch the Streamlit app (see Quick Start)
3. Enter a high-altitude related question
4. Click **Get Answer**

**Example questions:**
- What are the symptoms of altitude sickness?
- How do I acclimatize properly?
- What gear do I need for high-altitude climbing?
- What is HACE and HAPE?

⚠️ **Disclaimer:** This bot only answers questions related to high-altitude topics. For unrelated questions, it will politely redirect you.

## 📂 Extending the Knowledge Base

Add CSV or TXT files to the `data/` folder to extend the knowledge base. The default `high_altitude_knowledge.csv` is loaded automatically. To rebuild the vector store after adding files, delete the `chrome_langchain_db/` folder and restart the app.

## 🛠 Tech Stack

| Component | Technology |
|-----------|------------|
| LLM | Ollama (local) |
| RAG | LangChain |
| Vector Store | ChromaDB |
| Embeddings | Ollama (mxbai-embed-large) |
| Dashboard | Streamlit |

## 📄 License

MIT License — see [LICENSE](LICENSE) for details.
