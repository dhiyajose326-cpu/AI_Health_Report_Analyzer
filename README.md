# 🩺 AI Health Report Analyzer

An AI-powered Health Report Analyzer that helps users understand their medical laboratory reports using Generative AI.

Users can upload a health report (PDF), and the application extracts the report, analyzes it using an LLM, and generates an easy-to-understand explanation along with personalized health recommendations.

---

## 🚀 Features

- 📄 Upload medical laboratory reports in PDF format
- 🤖 AI-powered report interpretation using Groq LLM
- 🔍 Extracts report text using PyMuPDF
- 🧠 LangGraph-based AI workflow
- 🚨 Identifies abnormal parameters
- 💡 Provides personalized health recommendations
- 📋 Generates follow-up suggestions
- ⚠ Includes medical disclaimer
- 📥 Download AI analysis as a professionally formatted PDF

---

## 🛠 Tech Stack

| Technology | Purpose |
|------------|---------|
| Python | Backend |
| Streamlit | User Interface |
| LangGraph | AI Workflow |
| Groq (Llama 3.3 70B) | Large Language Model |
| PyMuPDF | PDF Text Extraction |
| ReportLab | PDF Generation |
| python-dotenv | Environment Variable Management |

---

## 📂 Project Structure

```text
AI_Health_Report_Analyzer/
│
├── agents/
│   ├── groq_analyzer.py
│   └── pdf_reader.py
│
├── utils/
│   └── pdf_generator.py
│
├── app.py
├── workflow.py
├── state.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## ⚙ Installation

### Clone the repository

```bash
git clone https://github.com/dhiyajose326-cpu/AI_Health_Report_Analyzer.git
```

### Navigate into the project

```bash
cd AI_Health_Report_Analyzer
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Create a `.env` file

```env
GROQ_API_KEY=your_api_key_here
```

### Run the application

```bash
streamlit run app.py
```

---

## 🧠 How It Works

1. User uploads a medical laboratory report.
2. PyMuPDF extracts the report text.
3. LangGraph manages the AI workflow.
4. Groq LLM analyzes the report.
5. AI generates:
   - Overall Health Summary
   - Abnormal Parameters
   - Personalized Tips
   - Lifestyle Recommendations
   - Follow-up Suggestions
6. The analysis can be downloaded as a PDF.

---

## 📸 Sample Workflow

```text
Upload Report
      │
      ▼
Extract Text
      │
      ▼
AI Analysis
      │
      ▼
Health Summary
      │
      ▼
Download PDF
```

---

## ⚠ Disclaimer

This application is intended for educational and informational purposes only.

It is **not** a substitute for professional medical advice, diagnosis, or treatment. Always consult a qualified healthcare professional regarding any medical concerns.

---

## 👨‍💻 Team

IBM SkillsBuild AI Project

- Dhiya Jose
- Hima Hajara Naaz
- Anjana Babu
- Shady Abdul Nazer

---

## 📄 License

This project was developed as part of the IBM SkillsBuild AI Internship Program.
