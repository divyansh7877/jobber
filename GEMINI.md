# GEMINI.md - Jobber Project Context

This file provides the necessary context and instructions for AI agents working on the **Jobber** project.

## Project Overview

**Jobber** is an AI-powered job application pipeline designed to automate the process of finding, filtering, and scoring job opportunities. It scrapes multiple job boards, stores results in a local database, and uses Large Language Models (LLMs) to evaluate how well each job matches a candidate's resume.

### Architecture & Data Flow
1.  **Fetch**: `fetcher.py` uses the `JobSpy` library to scrape LinkedIn, Indeed, Glassdoor, and other platforms.
2.  **Store**: `db.py` manages a local SQLite database (`jobs.db`) to store job details and prevent duplicates.
3.  **Score**: `scorer.py` reads `resume.txt` and uses `LiteLLM` to score each new job (0-100) based on fit.
4.  **Report**: `report.py` filters and displays the highest-scoring job matches.
5.  **Orchestrate**: `jobber.py` provides a single entry point to run the entire pipeline.

## Key Technologies
- **Python 3.10+**
- **SQLite**: Local relational database.
- **python-jobspy**: Job scraping library.
- **LiteLLM**: Universal wrapper for LLM APIs (OpenAI, Gemini, Anthropic, local providers).
- **Pandas**: Data manipulation for job listings.
- **dotenv**: Environment variable management.

## Building and Running

### Prerequisites
- Python 3 installed.
- Virtual environment recommended.
- API keys for your preferred LLM (e.g., `OPENAI_API_KEY`, `GEMINI_API_KEY`).

### Installation
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### Configuration
1.  Create a `.env` file based on the following template:
    ```env
    OPENAI_API_KEY=your_key_here
    GEMINI_API_KEY=your_key_here
    LLM_MODEL=gpt-4o-mini  # or gemini/gemini-1.5-flash
    ```
2.  Update `resume.txt` with your professional background and preferences.

### Execution Commands
- **Full Pipeline (Recommended)**:
  ```bash
  python jobber.py --query "Software Engineer" --location "Remote" --limit 20
  ```
- **Manual Fetching**:
  ```bash
  python fetcher.py --query "Backend Engineer" --location "San Francisco" --limit 50
  ```
- **Manual Scoring**:
  ```bash
  python scorer.py
  ```
- **View Report**:
  ```bash
  python report.py --min-score 85
  ```

## Development Conventions

- **Modular Design**: Keep database logic in `db.py`, scraping in `fetcher.py`, and LLM logic in `scorer.py`.
- **LiteLLM Integration**: Use `litellm.completion` for all LLM calls to maintain model-agnostic flexibility.
- **CLI Standards**: Use `argparse` for script arguments and provide sensible defaults.
- **Error Handling**: Implement try-except blocks around network calls (scraping and LLM requests) to ensure the pipeline doesn't crash on a single failure.
- **Database Schema**: All job IDs must be unique (enforced by `PRIMARY KEY` in SQLite) to prevent duplicate entries from multiple scrapes.

## Future Roadmap (TODOs)
- [ ] Add support for multiple resumes/profiles.
- [ ] Implement automated job application submission for supported sites.
- [ ] Add a web-based dashboard for easier job management.
- [ ] Integrate with local LLMs (Ollama/NemoClaw) for privacy-conscious scoring.
