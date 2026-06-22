# 🕵️ Misinformation Pattern Analyzer

An NLP-powered tool that detects manipulation tactics, emotional triggers, vague/unverifiable claims, and propaganda techniques in any text — news articles, social posts, or forwarded messages.

![Python](https://img.shields.io/badge/Python-3.11-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-1.34-red)
![Gemini](https://img.shields.io/badge/Gemini-2.5--Flash-4285F4)
![License](https://img.shields.io/badge/License-MIT-green)

---

## 🎯 Problem Statement

Misinformation and manipulative content spread faster than fact-checkers can keep up with. Most readers can sense something feels "off" about a piece of text but can't articulate *why* — which makes them vulnerable to emotional manipulation, vague pseudo-scientific claims, and classic propaganda tactics.

**This tool makes the invisible visible** — breaking down *why* a text is manipulative into clear, explainable, structured signals.

---

## ✨ Features

- 🚦 **Misinformation Risk Score** (0–100) with a clear verdict (Low / Moderate / High / Very High Risk)
- 😡 **Emotional Manipulation Detection** — identifies fear, outrage, and urgency triggers with exact phrases flagged
- 🔍 **Fact-Checkability Analysis** — flags vague, unverifiable claims like "studies show..." with no source
- 🎭 **Propaganda Technique Classifier** — detects tactics like Strawman, Appeal to Fear, Cherry Picking, False Dichotomy, Bandwagon, Ad Hominem
- 📋 **Structured JSON Output** — fully parseable, explainable, and auditable results
- 🖥️ **Technical Dashboard UI** — dark theme, monospace styling, color-coded risk metrics

---

## ⚙️ How It Works

1. User pastes any text — article, social post, forwarded message, etc.
2. The text is sent to **Google Gemini (`gemini-2.5-flash`)** with a structured analysis prompt
3. Gemini returns a strict JSON object containing scores, explanations, and detected techniques
4. The Streamlit dashboard renders this into an interactive, color-coded breakdown

---

## 🛠️ Tech Stack

| Component | Technology |
|---|---|
| LLM / Reasoning | Google Gemini (`gemini-2.5-flash`) via `google-genai` SDK |
| Frontend & Backend | Streamlit |
| Language | Python 3.11 |
| Styling | Custom CSS (dark/technical dashboard theme) |
| Deployment | Streamlit Cloud / Render |

---

## 📁 Project Structure
misinfo-analyzer/

├── app.py                 # Streamlit dashboard UI

├── utils/

│   ├── init.py

│   └── analyzer.py        # Gemini API logic + prompt engineering

├── requirements.txt

├── runtime.txt             # Pins Python version for deployment

├── Procfile                 # Render deployment config

├── .env.example

├── .gitignore

└── README.md
---

## 🚀 Setup & Run Locally

### 1. Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/misinfo-analyzer.git
cd misinfo-analyzer
```

### 2. Create a virtual environment
```bash
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # Mac/Linux
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Add your Gemini API key
Create a `.env` file in the root folder:
```env
GEMINI_API_KEY=your_key_here
```
> Get a free key at [aistudio.google.com/apikey](https://aistudio.google.com/apikey)

### 5. Run the app
```bash
streamlit run app.py
```

The app will open at `http://localhost:8501`

---

## 📊 Output Structure

The analyzer returns structured JSON like this:

```json
{
  "risk_score": 88,
  "emotional_manipulation": {
    "score": 90,
    "explanation": "...",
    "triggers_found": ["BREAKING", "TRUTH"]
  },
  "fact_checkability": {
    "score": 85,
    "explanation": "...",
    "vague_claims": ["Studies show that..."]
  },
  "propaganda_techniques": [
    {
      "technique": "Appeal to Fear",
      "explanation": "..."
    }
  ],
  "overall_summary": "...",
  "verdict": "Very High Risk"
}
```

---

## 🌐 Live Demo

🔗 [Add your deployed link here once live]

---

## 🔮 Future Improvements

- Add a classic ML baseline (TF-IDF + Logistic Regression) trained on a fake-news dataset for comparison against the LLM
- Source credibility lookup for shared URLs
- Browser extension for real-time analysis while scrolling social media
- Multi-language support

---

## ⚠️ Disclaimer

This tool provides **AI-generated analysis for educational purposes** and is **not a substitute for professional fact-checking**. Always verify claims through trusted, primary sources.

---

## 📄 License

MIT License — feel free to use, modify, and build on this project.