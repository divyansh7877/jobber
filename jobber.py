import subprocess
import argparse
import sys
import json
import time
import random

def run_command(command):
    print(f"Executing: {' '.join(command)}")
    result = subprocess.run(command, capture_output=False, text=True)
    if result.returncode != 0:
        print(f"Error executing {' '.join(command)}")
        return False
    return True

def main():
    parser = argparse.ArgumentParser(description='Jobber Master Script')
    parser.add_argument('--query', type=str, default='Software Engineer')
    parser.add_argument('--location', type=str, default='Remote')
    parser.add_argument('--limit', type=int, default=10)
    parser.add_argument('--config', type=str, help='Path to a JSON config file for multiple searches')
    parser.add_argument('--output-csv', type=str, help='Path to save results to a CSV file')
    
    args = parser.parse_args()
    
    queries = [args.query]
    locations = [args.location]
    limit = args.limit
    hours = 24

    # Load from config if provided
    if args.config:
        try:
            with open(args.config, 'r') as f:
                config = json.load(f)
                queries = config.get('queries', [args.query])
                locations = config.get('locations', [args.location])
                limit = config.get('limit_per_search', args.limit)
                hours = config.get('hours_old', 24)
                print(f"Loaded config from {args.config}: {len(queries)} queries and {len(locations)} locations.")
        except Exception as e:
            print(f"Error loading config: {e}")
            return

    print("--- Step 1: Fetching Jobs ---")
    search_count = 0
    total_searches = len(queries) * len(locations)
    
    for q in queries:
        for l in locations:
            search_count += 1
            print(f"\n--- Search {search_count}/{total_searches}: '{q}' in '{l}' ---")
            
            fetch_cmd = [sys.executable, "fetcher.py", "--query", q, "--location", l, "--limit", str(limit), "--hours", str(hours)]
            run_command(fetch_cmd)
            
            # Small delay between different searches if we have more to do
            if search_count < total_searches:
                delay = random.uniform(5, 10)
                print(f"Waiting {delay:.1f}s before next search combination...")
                time.sleep(delay)

    print("\n--- Step 2: Scoring Jobs with AI ---")
    # Scorer processes ALL new jobs in the DB
    if not run_command([sys.executable, "scorer.py"]):
        return

    print("\n--- Step 3: Generating Top Matches ---")
    report_cmd = [sys.executable, "report.py", "--min-score", "80"]
    if args.output_csv:
        report_cmd.extend(["--csv", args.output_csv])
    run_command(report_cmd)

if __name__ == "__main__":
    main()
