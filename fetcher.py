import os
import argparse
import time
import random
import pandas as pd
from jobspy import scrape_jobs
from db import init_db, save_jobs
from dotenv import load_dotenv

load_dotenv()

def fetch_jobs(search_term, location, results_wanted=50, hours_old=24):
    print(f"Fetching up to {results_wanted} jobs for '{search_term}' in '{location}'...")
    
    # sites: list of job sites to scrape
    sites = ["linkedin", "indeed", "glassdoor", "zip_recruiter", "google"]
    all_jobs = []
    
    # Scrape each site individually with a random delay to avoid blocks
    for site in sites:
        print(f"  Scraping {site}...")
        try:
            jobs = scrape_jobs(
                site_name=[site],
                search_term=search_term,
                location=location,
                results_wanted=results_wanted // len(sites), # Distribute results across sites
                hours_old=hours_old,
            )
            if not jobs.empty:
                all_jobs.append(jobs)
                print(f"    Found {len(jobs)} jobs on {site}.")
        except Exception as e:
            print(f"    Error scraping {site}: {e}")
        
        # Random sleep between 2-5 seconds
        if site != sites[-1]:
            time.sleep(random.uniform(2, 5))
    
    if not all_jobs:
        return pd.DataFrame()
        
    combined_jobs = pd.concat(all_jobs, ignore_index=True)
    print(f"Total jobs found: {len(combined_jobs)}.")
    return combined_jobs

def main():
    parser = argparse.ArgumentParser(description='Fetch jobs using JobSpy.')
    parser.add_argument('--query', type=str, help='Search query (e.g., "Software Engineer")', default='Software Engineer')
    parser.add_argument('--location', type=str, help='Location (e.g., "Remote", "New York")', default='Remote')
    parser.add_argument('--limit', type=int, help='Max results to fetch', default=50)
    parser.add_argument('--hours', type=int, help='Hours old', default=24)
    
    args = parser.parse_args()
    
    init_db()
    
    jobs_df = fetch_jobs(args.query, args.location, args.limit, args.hours)
    
    if len(jobs_df) > 0:
        new_count = save_jobs(jobs_df)
        print(f"Saved {new_count} new jobs to database.")
    else:
        print("No jobs found.")

if __name__ == "__main__":
    main()
