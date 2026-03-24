# Jobber: AI-Powered Job Application System

An automated pipeline to find and filter jobs using JobSpy and LLM-based scoring.

## Features
- Scrapes LinkedIn, Indeed, Glassdoor, ZipRecruiter, and Google Jobs.
- Stores jobs in a local SQLite database (no duplicates).
- Scores jobs against your resume using an LLM (OpenAI, Anthropic, or local via NemoClaw).
- Generates a report of high-fit job opportunities.

## Setup

1. **Install Dependencies:**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```

2. **Configure Environment:**
   Create a `.env` file with your API keys:
   ```env
   OPENAI_API_KEY=your_key_here
   LLM_MODEL=gpt-4o-mini
   ```

3. **Update Resume:**
   Edit `resume.txt` with your professional background and preferences.

## Usage

### 1. Fetch Jobs
Fetch the latest jobs from major boards:
```bash
python fetcher.py --query "Software Engineer" --location "Remote" --limit 20
```

### 2. Score Jobs
Evaluate the newly fetched jobs against your resume:
```bash
python scorer.py
```

### 3. Generate Report
See your best matches:
```bash
python report.py --min-score 85
```

## Integration with NemoClaw
If you have NemoClaw installed, you can configure `litellm` in `scorer.py` to point to your local NemoClaw privacy router or OpenShell runtime for secure local evaluation.
