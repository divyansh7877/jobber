#!/bin/bash

# Get the directory where the script is located
PROJECT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
cd "$PROJECT_DIR"

# Path to the virtual environment's python
PYTHON_EXEC="$PROJECT_DIR/.venv/bin/python"

# Default config and output paths
CONFIG_FILE="$PROJECT_DIR/config.json"
OUTPUT_CSV="$PROJECT_DIR/reports/job_report_$(date +\%Y-\%m-\%d).csv"
LOG_FILE="$PROJECT_DIR/jobber.log"

echo "--- Jobber Pipeline Started at $(date) ---" | tee -a "$LOG_FILE"

# Run the pipeline
"$PYTHON_EXEC" jobber.py --config "$CONFIG_FILE" --output-csv "$OUTPUT_CSV" >> "$LOG_FILE" 2>&1

if [ $? -eq 0 ]; then
    echo "--- Jobber Pipeline Finished Successfully at $(date) ---" | tee -a "$LOG_FILE"
    echo "Results saved to: $OUTPUT_CSV"
else
    echo "--- Jobber Pipeline Failed at $(date) ---" | tee -a "$LOG_FILE"
fi
