# 📚 AI PDF Research Assistant

An intelligent document analysis tool built with **Streamlit** and **Google Gemini AI** that lets you upload PDF files and interact with them using natural language.

![Python](https://img.shields.io/badge/Python-3.11+-blue?logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-1.67-red?logo=streamlit)
![Google Gemini](https://img.shields.io/badge/Google%20Gemini-AI-orange?logo=google)
![License](https://img.shields.io/badge/License-MIT-green)

---

## ✨ Features

- 📄 **Smart PDF Analysis** — Extracts and processes up to 50,000 characters from any PDF
- 💬 **AI Q&A with Memory** — Ask questions about your document with full conversation history (Gemini remembers your last 3 exchanges)
- ✨ **Instant Summaries** — Generate structured summaries with key topics, points, concepts, and conclusions
- ⬇️ **Download Results** — Export chat history and summaries as `.txt` files
- 🗑️ **Clear & Regenerate** — Reset conversations or regenerate summaries on demand
- 🎨 **Beautiful Dark UI** — Custom gradient theme built with Streamlit

---

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| [Streamlit](https://streamlit.io) | Web app framework |
| [Google Gemini AI](https://ai.google.dev) | Language model (gemini-2.0-flash-lite) |
| [pypdf](https://pypdf.readthedocs.io) | PDF text extraction |
| [python-dotenv](https://pypi.org/project/python-dotenv/) | Environment variable management |

---

## 🚀 Run Locally

### 1. Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/AI_PDF_Research_Assistant.git
cd AI_PDF_Research_Assistant
```

### 2. Create a virtual environment
```bash
python -m venv venv
venv\Scripts\activate      # Windows
# or
source venv/bin/activate   # Mac/Linux
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Add your Gemini API key
Create a `.env` file in the project root:
```
GEMINI_API_KEY=your_gemini_api_key_here
```
Get your free API key at [Google AI Studio](https://aistudio.google.com/apikey).

### 5. Run the app
```bash
streamlit run app.py
```

---

## ☁️ Deploy on Streamlit Community Cloud

1. Push this repo to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Click **"New app"** → select this repository → set `app.py` as the main file
4. Under **Advanced settings → Secrets**, add:
```toml
GEMINI_API_KEY = "your_gemini_api_key_here"
```
5. Click **Deploy** — your app will be live at a public URL!

---

## 📁 Project Structure

```
AI_PDF_Research_Assistant/
├── app.py              # Main Streamlit application
├── pdf_reader.py       # PDF text extraction utility
├── requirements.txt    # Python dependencies
├── .env                # API key (local only, NOT committed)
├── .gitignore          # Git ignore rules
└── README.md           # This file
```

---

## 🔐 Security Note

The `.env` file containing your API key is listed in `.gitignore` and will **never** be pushed to GitHub.
When deploying to Streamlit Cloud, add your API key through the **Secrets** panel in the app settings.

---

## 👨‍💻 Author

Built by **Justin John**
