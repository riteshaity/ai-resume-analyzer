## 🤖 AI Resume Analyzer

AI Resume Analyzer is a smart web app and browser extension that helps job seekers optimize their resumes for specific job descriptions. Using AI (OpenAI GPT-3.5/GPT-4), it analyzes your resume, matches keywords, calculates ATS scores, and provides actionable suggestions to improve your chances of landing your dream job! 🚀

## ✨ Features

📄 Upload your PDF resume and input a job description.

🔍 Extracts keywords from the job description and checks matches in your resume.

📊 Calculates ATS (Applicant Tracking System) score based on keyword match & formatting.

💡 Provides AI-powered suggestions for missing skills, keywords, and formatting improvements.

👀 Preview the first 500 characters of your resume for quick insight.

🛠️ Can be integrated as a browser extension for seamless resume analysis.

## 🛠️ Tech Stack

Backend: Python, Django, Django REST Framework

AI: OpenAI GPT-3.5 / GPT-4

Frontend: HTML, CSS, JavaScript

PDF Handling: PyPDF2

Environment Management: .env for API keys (never commit!)

Version Control: Git & GitHub

## 🚀 Installation

Clone the repository

git clone https://github.com/riteshaity/ai-resume-analyzer.git
cd ai-resume-analyzer


Create a virtual environment

python -m venv .venv
source .venv/bin/activate   # Linux/Mac
.venv\Scripts\activate      # Windows


Install dependencies

pip install -r requirements.txt


Setup environment variables

Create a .env file in the root directory:

OPENAI_API_KEY=your_openai_api_key_here


Run migrations

python manage.py migrate


Start the server

python manage.py runserver


Open in browser:
Navigate to http://127.0.0.1:8000/ and upload your resume with a job description. 🎉

## 📝 Usage

Upload a PDF resume.

Enter the job description.

View results:

✅ Matched keywords

📊 ATS score

💡 AI suggestions

## ⚠️ Notes

🔒 Do not commit your .env file to GitHub — it contains your API key.

💸 AI suggestions use OpenAI GPT — ensure your API quota is sufficient.

⚡ Supports GPT-3.5-turbo and GPT-4 models.

## 🤝 Contributing

Fork the repository.

Create a new branch: git checkout -b feature/your-feature

Make your changes and commit: git commit -m "Add new feature"

Push to your branch: git push origin feature/your-feature

Open a Pull Request.

📜 License

This project is licensed under the MIT License.
