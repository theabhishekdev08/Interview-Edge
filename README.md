# Interview Edge – AI Interview & Assignment Evaluation System

Interview Edge is an AI-powered web application designed to help candidates prepare for technical interviews through resume analysis, skill-based assessments, and AI assistance.

The application uses Natural Language Processing (NLP) to extract information from resumes and Ollama with the Llama 3.2 model to generate interview questions and provide AI chatbot responses.

## 🚀 Features

- **Resume Upload:** Upload PDF and DOCX resumes.
- **Resume Analysis:** Extract candidate details, skills, education, and experience.
- **Skill Selection:** Select skills for personalized assessments.
- **AI Question Generation:** Generate skill-based multiple-choice questions using Ollama.
- **Timed Assessment:** Take tests with automatic submission.
- **Result Evaluation:** Calculate scores and display assessment results.
- **Data Visualization:** View performance through charts.
- **PDF Report:** Download assessment results.
- **AI HelpBot:** Get assistance through an AI-powered chatbot.

## 🛠️ Technologies Used

- Python
- Streamlit
- Natural Language Processing (NLP)
- spaCy
- Ollama
- Llama 3.2
- PDFMiner
- python-docx
- ReportLab
- Matplotlib / Plotly (if used in your project)

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/theabhishekdev08/Interview-Edge.git
cd Interview-Edge
```

### 2. Install Python Dependencies

```bash
pip install -r requirements.txt
```

### 3. Install Ollama

Download and install Ollama:

https://ollama.com/download

### 4. Download the AI Model

Open your terminal and run:

```bash
ollama pull llama3.2
```

### 5. Start Ollama

Make sure the Ollama application or service is running.

If needed, run:

```bash
ollama serve
```

### 6. Run the Application

```bash
streamlit run main.py
```

Open the local URL displayed in your terminal to use Interview Edge.

## 📁 Project Workflow

Resume Upload → Data Extraction → Skill Selection → AI Question Generation → Test Execution → Evaluation → Visualization → PDF Report

## 🎯 Project Objective

The main objective of Interview Edge is to simplify interview preparation by combining resume analysis, AI-generated assessments, automated evaluation, and personalized AI assistance in one platform.

## 👨‍💻 Developer

**Abhishek**

GitHub: https://github.com/theabhishekdev08

---

*Interview Edge – Making Interview Preparation Smarter with AI.*
