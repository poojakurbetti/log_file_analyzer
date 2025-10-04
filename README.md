# Log File Analyzer

A Python + pandas tool to parse application or test log files, extract structured information, and generate summary reports. Ideal for QA automation and software testing workflows.

## Features
- Parse log files to extract timestamp, log level, and messages
- Generate a detailed CSV of all log entries (`parsed_logs.csv`)
- Generate a summary report of log levels (`log_summary.csv`)
- Supports INFO, WARNING, and ERROR levels
- Easily extendable to larger logs or different log formats

## Project Structure
log_file_analyzer/
├── data/
│ └── app.log
├── analyzer.py
├── requirements.txt
└── README.md

## Requirements
- Python 3.x
- pandas
- re (standard Python library)

## Requirements
```markdown
## Usage
   pip install -r requirements.txt
   python analyzer.py
