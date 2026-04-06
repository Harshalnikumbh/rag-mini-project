# 🧠 CompanyBrain — HR Policy RAG Chatbot

A production-ready **Retrieval-Augmented Generation (RAG)** chatbot that answers employee questions about company HR policies using your own PDF documents. Built with Flask, Groq LLaMA, and a sleek dark-themed chat UI.

---

## 📸 Preview

> Dark-themed chat interface with markdown-rendered responses, example prompts, and a custom modal UI.

---

## ✨ Features

- 📄 **PDF Ingestion** — Parses and chunks your HR policy PDFs automatically
- 🔍 **Semantic Search** — Retrieves the most relevant policy chunks using vector embeddings
- 🤖 **LLM-Powered Answers** — Uses Groq's LLaMA 3.3 70B for fast, accurate, policy-grounded responses
- 💬 **Chat Interface** — Clean dark-themed UI with markdown rendering
- 🧹 **Conversation History** — Tracks chat context with a custom clear-history modal
- ⚡ **Fast Inference** — Groq API delivers near-instant responses

---

## 🗂️ Project Structure

```
companybrain/
│
├── Data/
│   └── HR-Guide-Policy.pdf       # Your HR policy PDF(s)
│
├── static/
│   ├── script.js                 # Frontend chat logic
│   └── style.css                 # Dark theme styles
│
├── templates/
│   └── index.html                # Chat UI template
│
├── chunking.py                   # PDF parsing and chunking
├── embedding.joblib              # Saved vector embeddings
├── hr_policy_chunks.json         # Chunked policy data
├── vector_embedding.py           # Embedding generation
├── retrive.py                    # Semantic retrieval logic
├── response_LLM.py               # Groq LLM answer generation
├── main.py                       # Flask app entry point
├── requirements.txt              # Python dependencies
├── .env                          # API keys (not committed)
└── .gitignore
```

---

## 🚀 Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/companybrain.git
cd companybrain
```

### 2. Create a Virtual Environment

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Setup — API Keys

### Get Your Groq API Key

1. Go to [https://console.groq.com](https://console.groq.com)
2. Sign up or log in
3. Navigate to **API Keys** in the left sidebar
4. Click **Create API Key** and copy it

### Create the `.env` File

In the root of the project (`companybrain/`), create a file named `.env`:

```bash
# Windows
type nul > .env

# macOS / Linux
touch .env
```

Add the following content to `.env`:

```env
GROQ_API_KEY=your_groq_api_key_here
```

> ⚠️ **Never commit your `.env` file.** It is already listed in `.gitignore`.

---

## 📄 Adding Your HR Policy PDF

1. Place your HR policy PDF inside the `Data/` folder
2. Update the file path in `chunking.py` if your filename differs from `HR-Guide-Policy.pdf`

---

## ⚙️ Build the Knowledge Base

Run these scripts **once** to parse your PDF and generate embeddings:

```bash
# Step 1: Chunk the PDF into policy sections
python chunking.py

# Step 2: Generate and save vector embeddings
python vector_embedding.py
```

This will create:
- `hr_policy_chunks.json` — structured policy chunks
- `embedding.joblib` — saved vector embeddings for fast retrieval

> You only need to re-run these if you update your HR policy PDF.

---

## ▶️ Run the Application

```bash
python main.py
```

Then open your browser and go to:

```
http://127.0.0.1:5000
```

---

## 🧠 How It Works

```
User Question
     │
     ▼
Semantic Search (retrive.py)
     │  Finds top-k most relevant policy chunks
     │  using cosine similarity on embeddings
     ▼
Context Builder
     │  Assembles retrieved chunks into a prompt
     ▼
Groq LLM — LLaMA 3.3 70B (response_LLM.py)
     │  Generates a policy-grounded answer
     ▼
Flask API → Chat UI
     │  Renders markdown-formatted response
     ▼
User sees formatted answer
```

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| Frontend | HTML, CSS, Vanilla JS, Marked.js |
| Backend | Python, Flask |
| LLM | Groq API — LLaMA 3.3 70B Versatile |
| Embeddings | Sentence Transformers / scikit-learn |
| Vector Store | In-memory (joblib) |
| PDF Parsing | PyMuPDF / pdfplumber |

---

## 📦 requirements.txt

Make sure your `requirements.txt` includes at minimum:

```
flask
groq
python-dotenv
sentence-transformers
scikit-learn
pymupdf
joblib
```

---

## 🔒 .gitignore

Your `.gitignore` should include:

```
__pycache__/
.env
*.joblib
venv/
*.pyc
```

---

## 🙋 FAQ

**Q: Can I use multiple HR policy PDFs?**  
Yes — update `chunking.py` to loop over multiple files in the `Data/` folder.

**Q: Which Groq models are supported?**  
Any model available on Groq works. The default is `llama-3.3-70b-versatile`. You can swap it in `response_LLM.py`.

**Q: How do I update the knowledge base after editing the PDF?**  
Re-run `chunking.py` followed by `vector_embedding.py`, then restart the Flask server.

**Q: Is conversation history stored persistently?**  
No — history is stored in-memory and resets when the server restarts. This is by design for a stateless HR assistant.

