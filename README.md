# Jobber: AI-Powered Job Search Pipeline

**Jobber** is an automated tool designed to streamline the job search process by scraping multiple job boards, evaluating job descriptions against your resume using an LLM, and generating a filtered report of high-potential matches.

## 🚀 Features

-   **Multi-Site Scraping**: Uses `JobSpy` to fetch listings from LinkedIn, Indeed, Glassdoor, and more.
-   **AI-Powered Scoring**: Leverages `LiteLLM` (GPT, Gemini, Anthropic) to score job fit (0-100) based on your unique resume.
-   **Configurable Searches**: Define multiple query and location combinations in a single `config.json`.
-   **Automated Pipeline**: Orchestrate the entire flow (Fetch → Score → Report) with one command.
-   **Cron-Ready**: Includes a shell script and CSV export for daily automated runs.
-   **Deduplication**: Built-in SQLite storage prevents rescanning or rescoving jobs you've already seen.

## 🛠️ Installation

1.  **Clone and Setup**:
    ```bash
    git clone <your-repo-url>
    cd jobber
    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt
    ```

2.  **Configuration**:
    -   Copy `.env.example` to `.env` and add your API keys.
    -   Update `resume.txt` with your professional details.
    -   Modify `config.json` to define your desired roles and locations.

## 🏃 Usage

### Full Pipeline
Run everything manually:
```bash
python jobber.py --config config.json --output-csv report.csv
```

### Advanced Reporting
Filter existing results in the database:
```bash
python report.py --min-score 90 --company "Google" --title "Backend"
```

### Automation
To automate daily runs, use the provided shell script:
```bash
chmod +x run_jobber.sh
./run_jobber.sh
```
Add it to your crontab: `0 8 * * * /path/to/jobber/run_jobber.sh`

## 📁 Project Structure

-   `fetcher.py`: Scrapes job boards.
-   `scorer.py`: Evaluates jobs using AI.
-   `report.py`: Generates CLI and CSV reports.
-   `db.py`: Database management.
-   `jobber.py`: The main orchestrator.
-   `config.json`: Search profiles.

## 📜 License
MIT
