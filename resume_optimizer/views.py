from django.http import JsonResponse
from rest_framework.decorators import api_view
import PyPDF2
import os
import re
import openai
from dotenv import load_dotenv

# Load OpenAI API Key from .env
load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY")

@api_view(["POST"])
def analyze_resume(request):
    if "resume_file" not in request.FILES:
        return JsonResponse({"error": "No file uploaded"}, status=400)

    resume_file = request.FILES["resume_file"]
    
    if resume_file.size == 0:
        return JsonResponse({"error": "Uploaded file is empty"}, status=400)

    try:
        resume_text = extract_text_from_pdf(resume_file)
        job_description = request.POST.get("job_description", "")

        if not job_description:
            return JsonResponse({"error": "Job description is required"}, status=400)

        # Extract keywords from job description
        job_keywords = extract_keywords(job_description)
        matched_keywords = [word for word in job_keywords if word in resume_text.lower()]
        matched_keywords = sorted(set(matched_keywords)) 
        ats_score = round((len(matched_keywords) / len(job_keywords)) * 100, 2) if job_keywords else 0

        # AI-Powered Resume Suggestions using OpenAI
        ai_suggestions = generate_ai_suggestions(resume_text, job_description)

        return JsonResponse({
            "resume_text": resume_text[:500],  # Sending only first 500 characters for preview
            "matched_keywords": matched_keywords,
            "total_matched": len(matched_keywords),
            "ats_score": ats_score,
            "ai_suggestions": ai_suggestions
        })

    except Exception as e:
        return JsonResponse({"error": str(e)}, status=500)


def extract_text_from_pdf(file):
    """Extracts text from uploaded PDF resume."""
    try:
        reader = PyPDF2.PdfReader(file)
        text = "\n".join(page.extract_text() for page in reader.pages if page.extract_text())
        return text if text else "No text found"
    except Exception as e:
        raise e


def extract_keywords(job_description):
    """Extracts job-relevant keywords (basic implementation)."""
    words = re.findall(r'\b\w+\b', job_description.lower())
    stopwords = {"and", "or", "with", "the", "to", "of", "in", "for", "a", "an"}
    return [word for word in words if word not in stopwords and len(word) > 2]

def calculate_ats_score(resume_text, job_keywords, matched_keywords):
    """Calculates ATS score based on keyword matching and resume formatting."""
    keyword_score = (len(matched_keywords) / len(job_keywords)) * 100 if job_keywords else 0

    # Formatting Score - Check for presence of important sections are been 
    section_keywords = ["education", "experience", "skills", "projects", "certifications"]
    section_score = sum(1 for section in section_keywords if section in resume_text.lower()) / len(section_keywords) * 100

    # Average ATS Score
    ats_score = (keyword_score * 0.7) + (section_score * 0.3)  # 70% keyword match, 30% formatting
    return round(ats_score, 2)

def generate_ai_suggestions(resume_text, job_description):
    """Uses OpenAI GPT-3.5/GPT-4 to suggest improvements."""
    try:
        prompt = (
            f"Analyze the following resume against this job description:\n\n"
            f"Resume:\n{resume_text}\n\nJob Description:\n{job_description}\n\n"
            "Suggest how the resume can be improved to match the job role. "
            "Be specific about missing skills, keywords, or formatting improvements."
        )

        response = openai.chat.completions.create(
            model="gpt-3.5-turbo",  # Change to "gpt-4" if needed
            messages=[
                {"role": "system", "content": "You are an expert career assistant."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=300
        )

        return response.choices[0].message.content if response.choices else "No AI suggestions available."
    except Exception as e:
        return f"AI Error: {str(e)}"
