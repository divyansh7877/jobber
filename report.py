from db import get_db_connection
import argparse
import csv
import os

def generate_report(min_score=80, company=None, title=None, csv_path=None):
    conn = get_db_connection()
    
    query = '''
        SELECT title, company, location, fit_score, fit_reason, job_url, created_at 
        FROM jobs 
        WHERE fit_score >= ? 
    '''
    params = [min_score]
    
    if company:
        query += " AND company LIKE ?"
        params.append(f"%{company}%")
    
    if title:
        query += " AND title LIKE ?"
        params.append(f"%{title}%")
        
    query += " ORDER BY fit_score DESC, created_at DESC"
    
    jobs = conn.execute(query, params).fetchall()
    conn.close()
    
    if not jobs:
        print(f"No jobs found with score >= {min_score} and the specified filters.")
        return
        
    print(f"\n--- Top {len(jobs)} Jobs (Score >= {min_score}) ---\n")
    for job in jobs:
        print(f"[{job['fit_score']}/100] {job['title']} at {job['company']} ({job['location']})")
        print(f"  Reason: {job['fit_reason']}")
        print(f"  Link: {job['job_url']}")
        print(f"  Found at: {job['created_at']}")
        print("-" * 50)

    if csv_path:
        # Convert sqlite3.Row objects to dictionaries for csv.DictWriter
        job_list = [dict(job) for job in jobs]
        keys = job_list[0].keys()
        
        # Ensure directory exists
        os.makedirs(os.path.dirname(os.path.abspath(csv_path)), exist_ok=True)
        
        with open(csv_path, 'w', newline='', encoding='utf-8') as f:
            dict_writer = csv.DictWriter(f, fieldnames=keys)
            dict_writer.writeheader()
            dict_writer.writerows(job_list)
        print(f"\nReport exported to CSV: {csv_path}")

def main():
    parser = argparse.ArgumentParser(description='Generate a report of top jobs.')
    parser.add_argument('--min-score', type=int, help='Minimum score to include', default=80)
    parser.add_argument('--company', type=str, help='Filter by company name', default=None)
    parser.add_argument('--title', type=str, help='Filter by job title', default=None)
    parser.add_argument('--csv', type=str, help='Path to save report as CSV', default=None)
    args = parser.parse_args()
    
    generate_report(args.min_score, args.company, args.title, args.csv)

if __name__ == "__main__":
    main()
