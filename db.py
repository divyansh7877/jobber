import sqlite3
import pandas as pd
import logging

def get_db_connection(db_path='jobs.db'):
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    return conn

def init_db(db_path='jobs.db'):
    conn = get_db_connection(db_path)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS jobs (
            id TEXT PRIMARY KEY,
            site TEXT,
            job_url TEXT,
            title TEXT,
            company TEXT,
            location TEXT,
            description TEXT,
            date_posted DATE,
            status TEXT DEFAULT 'new',
            fit_score INTEGER,
            fit_reason TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()

def save_jobs(df, db_path='jobs.db'):
    """
    Saves a Pandas DataFrame of jobs to the database.
    Only inserts new jobs (ignores duplicates based on ID).
    """
    conn = get_db_connection(db_path)
    # jobspy returns a dataframe with columns like 'id', 'site', 'job_url', etc.
    # We need to ensure we only keep columns that are in our schema.
    
    # Mapping jobspy columns to our database columns if needed.
    # JobSpy columns typically include: id, site, job_url, title, company, location, description, date_posted
    
    count = 0
    for _, row in df.iterrows():
        try:
            conn.execute('''
                INSERT INTO jobs (id, site, job_url, title, company, location, description, date_posted)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                row.get('id'), 
                row.get('site'), 
                row.get('job_url'), 
                row.get('title'), 
                row.get('company'), 
                row.get('location'), 
                row.get('description'), 
                row.get('date_posted')
            ))
            count += 1
        except sqlite3.IntegrityError:
            # Job already exists
            pass
    
    conn.commit()
    conn.close()
    return count

def get_new_jobs(db_path='jobs.db'):
    conn = get_db_connection(db_path)
    jobs = conn.execute("SELECT * FROM jobs WHERE status = 'new'").fetchall()
    conn.close()
    return jobs

def update_job_fit(job_id, fit_score, fit_reason, db_path='jobs.db'):
    conn = get_db_connection(db_path)
    conn.execute('''
        UPDATE jobs 
        SET fit_score = ?, fit_reason = ?, status = 'scored' 
        WHERE id = ?
    ''', (fit_score, fit_reason, job_id))
    conn.commit()
    conn.close()
