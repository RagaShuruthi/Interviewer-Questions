AI Interview Simulator

An AI-powered Interview Preparation Application built using Streamlit, Ollama, and Llama 3.2.

The system generates role-based technical interview questions and evaluates candidate answers with detailed feedback.

Features

Generate interview questions
Multiple job roles

- Python Developer
- Data Scientist
- Machine Learning Engineer
- Frontend Developer

Difficulty Levels

- Easy
- Medium
- Hard

AI-based answer evaluation

Provides:

- Score out of 10
- Strengths
- Weaknesses
- Correct Answer
- Improvement Tips

**How to Run the Project**
Prerequisites

Before running the project, ensure the following are installed:

- Python 3.10 or later
- Ollama
- Git (optional)

---

### Step 1: Clone or Download the Project

```bash
git clone <repository-url>
cd interview-simulator
```

Or download the ZIP file and extract it.

---

### Step 2: Create a Virtual Environment

#### Windows

```bash
python -m venv .venv
```

Activate the environment:

```bash
.venv\Scripts\activate
```

#### Linux/Mac

```bash
python3 -m venv .venv
source .venv/bin/activate
```

---

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

If `requirements.txt` is unavailable:

```bash
pip install streamlit langchain langchain-community ollama
```

---

### Step 4: Install Ollama

Download and install Ollama from:

https://ollama.com

Verify installation:

```bash
ollama --version
```

---

### Step 5: Download the Llama Model

```bash
ollama pull llama3.2
```

This will download the AI model used by the application.

---

### Step 6: Start the Ollama Server

Open a new terminal and run:

```bash
ollama serve
```

Keep this terminal running while using the application.

---

### Step 7: Run the Streamlit Application

Open another terminal, activate the virtual environment, and run:

```bash
streamlit run app.py
```

---

### Step 8: Access the Application

After running the command, Streamlit will display a local URL:

```text
Local URL: http://localhost:8501
```

Open the URL in your browser.

---

## Using the Application

1. Select a Job Role.
2. Select the Difficulty Level.
3. Click **Generate Question**.
4. Answer the interview question.
5. Click **Evaluate Answer**.
6. Review the AI-generated score, feedback, strengths, weaknesses, and improvement suggestions.

---

## ⚠️ Troubleshooting

### Model Not Found

```text
Error: model 'llama3.2' not found
```

Run:

```bash
ollama pull llama3.2
```

### Ollama Not Running

Make sure the Ollama server is running:

```bash
ollama serve
```

### Streamlit Not Found

Install Streamlit:

```bash
pip install streamlit
```

### Port Already in Use

Run on another port:

```bash
streamlit run app.py --server.port 8502
```

---

## Quick Start

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
ollama pull llama3.2
ollama serve
streamlit run app.py
```
