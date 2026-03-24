import os
import json
import time
import litellm
import re
from db import get_new_jobs, update_job_fit
from dotenv import load_dotenv

load_dotenv()

# Set up your model - change as needed in .env
MODEL_NAME = os.getenv("LLM_MODEL", "gpt-4o-mini")

def load_resume(file_path='resume.txt'):
    if not os.path.exists(file_path):
        print(f"Resume file {file_path} not found.")
        return "N/A"
    with open(file_path, 'r') as f:
        return f.read()

def clean_description(description):
    """
    Remove excessive whitespace to save tokens.
    """
    if not description:
        return ""
    return re.sub(r'\s+', ' ', description).strip()

def score_job(resume, job_title, job_company, job_description, max_retries=3):
    """
    Uses an LLM to score the job fit from 1-100.
    Includes retry logic and robust JSON parsing.
    """
    job_description = clean_description(job_description)
    if not job_description or len(job_description) < 50:
        return {"score": 0, "reason": "Insufficient job description for evaluation."}

    prompt = f"""
    You are an expert technical recruiter matching jobs to a candidate's background.
    
    Candidate Resume:
    {resume}
    
    Job Details:
    Title: {job_title}
    Company: {job_company}
    Description: {job_description[:4000]}
    
    Evaluate how well the candidate's background matches the job requirements.
    Return your evaluation strictly in JSON format with two keys:
    - "score": An integer from 0 to 100.
    - "reason": A brief one-sentence explanation for the score.
    """
    
    for attempt in range(max_retries):
        try:
            response = litellm.completion(
                model=MODEL_NAME,
                messages=[{"role": "user", "content": prompt}],
                response_format={ "type": "json_object" }
            )
            
            content = response.choices[0].message.content
            # Handle potential markdown code block wrappers
            if "```json" in content:
                content = content.split("```json")[1].split("```")[0].strip()
            elif "```" in content:
                content = content.split("```")[1].split("```")[0].strip()
            
            return json.loads(content)
        except Exception as e:
            if attempt < max_retries - 1:
                wait_time = (attempt + 1) * 2
                print(f"  Error calling LLM for job '{job_title}': {e}. Retrying in {wait_time}s...")
                time.sleep(wait_time)
            else:
                print(f"  Max retries reached for job '{job_title}': {e}")
                return {"score": 0, "reason": f"Evaluation failed: {str(e)}"}

def main():
    resume = load_resume()
    new_jobs = get_new_jobs()
    
    if not new_jobs:
        print("No new jobs to score.")
        return
        
    print(f"Scoring {len(new_jobs)} new jobs using {MODEL_NAME}...")
    
    for job in new_jobs:
        job_id = job['id']
        title = job['title']
        company = job['company']
        description = job['description']
        
        print(f"Scoring job: {title} at {company}...")
        result = score_job(resume, title, company, description)
        
        fit_score = result.get('score', 0)
        fit_reason = result.get('reason', "N/A")
        
        update_job_fit(job_id, fit_score, fit_reason)
        print(f"  Result: Score {fit_score} - {fit_reason}")

if __name__ == "__main__":
    main()
