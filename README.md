# 🚀 AI Full-Stack App Builder (Multi-Agent System)

An intelligent multi-agent system that takes a simple app idea and generates a full-stack project structure including **backend, frontend, and DevOps setup** using LLMs.

---

## 🧠 Overview

This project implements a **custom multi-agent orchestration system** where different AI agents collaborate to design and generate a complete application.

### 🔄 Pipeline

User Input → Planner → Backend → Frontend → DevOps → Validator → Output

---

## ✨ Features

* 🧠 Multi-agent architecture (Planner, Backend, Frontend, DevOps, Validator)
* ⚡ Powered by Groq LLM API
* 🏗️ Generates full-stack application structure
* 🔍 Validation layer to ensure consistency across components
* 🐳 Includes DevOps setup (Docker, CI/CD guidance)
* 🔄 Easily extendable and modular design

---

## 📁 Project Structure

```
AgentScope/
│
├── agents/
│   ├── planner.py
│   ├── backend.py
│   ├── frontend.py
│   ├── devops.py
│   ├── validator.py
│   └── groq_client.py
│
├── orchestrator.py
├── main.py
├── file_writer.py (optional for file generation)
├── .env
└── requirements.txt
```

---

## ⚙️ Setup

### 1️⃣ Clone the repository

```bash
git clone https://github.com/Sanvith6/AgentScope.git
cd AgentScope
```

---

### 2️⃣ Create virtual environment

```bash
python -m venv venv
venv\Scripts\activate   # Windows
```

---

### 3️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

---

### 4️⃣ Add API Key

Create a `.env` file:

```env
GROQ_API_KEY=your_api_key_here
```

---

## ▶️ Usage

Run the application:

```bash
python main.py
```

Enter your idea:

```
Build a HRMS app with login, dashboard, and leave management
```

---

## 🧪 Output

Currently, the system:

* Generates:

  * Backend architecture (FastAPI)
  * Frontend structure (React)
  * DevOps setup (Docker, CI/CD)
* Prints structured output in terminal

---

## 🚀 Future Improvements

* 🏗️ Generate actual project files (backend/frontend/devops)
* 🔁 Add iterative agent loops for refinement
* 🧠 Add memory and context sharing between agents
* 🌐 Deploy generated apps automatically
* 📦 Package as a CLI tool

---

## ⚠️ Limitations

* Output is currently text-based (not auto-generated files yet)
* Requires API key for LLM access
* Agent outputs may vary depending on prompt quality

---

## 🛠️ Tech Stack

* Python
* Groq API (LLM)
* FastAPI (backend generation)
* React (frontend generation)
* Docker & CI/CD (DevOps)

---

## 📌 Key Concept

This project demonstrates:

> “Custom multi-agent orchestration system powered by LLMs”

Instead of relying on frameworks, it uses **modular agents + controlled prompts** for better flexibility and stability.

---

## 🤝 Contributing

Feel free to fork and improve the project. Suggestions and improvements are welcome!

---

## 📜 License

MIT License

---

## ⭐ If you like this project

Give it a star ⭐ and share it!
