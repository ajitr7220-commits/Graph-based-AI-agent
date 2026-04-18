# 🧠 Graph-Based AI Agent (LangGraph + RAG)

## 🚀 Overview

A **single AI agent** that uses graph-based decision making to choose between:

* RAG (knowledge retrieval)
* Tools (actions/search)
* Memory (stored context)
* Direct LLM response

---

## ⚙️ Features

* Graph-based workflow (LangGraph style)
* RAG using local data (`data.txt`)
* Persistent memory (`memory.db`)
* Llama 3 via Groq/Ollama

---

## 🧠 Architecture

```
Input → Think → Decide → (RAG / Tool / Memory / LLM) → Output
```

---

## 🛠️ Tech Stack

Python • LangChain • LangGraph • Llama 3 • SQLite

---

## ▶️ Run

```bash
pip install -r requirements.txt
python app.py
```

---

## 🔐 Setup

Create `.env`:

```
GROQ_API_KEY=your_key
```

---

## 📌 Note

This is a **graph-based single-agent system**, not multi-agent.

---

## 👨‍💻 Author

Ajit Rout
