import pandas as pd
import re

# Read log file
with open("data/app.log", "r") as file:
    lines = file.readlines()

# Extract timestamp, level, message using regex
pattern = r"^(.*?) (INFO|WARNING|ERROR) (.*)$"
log_entries = []

for line in lines:
    match = re.match(pattern, line.strip())
    if match:
        timestamp, level, message = match.groups()
        log_entries.append({
            "timestamp": timestamp,
            "level": level,
            "message": message
        })

# Convert to DataFrame
df = pd.DataFrame(log_entries)

# Summary: count of each log level
summary = df['level'].value_counts().reset_index()
summary.columns = ['level', 'count']

# Save reports
df.to_csv("parsed_logs.csv", index=False)
summary.to_csv("log_summary.csv", index=False)

print("Log parsing complete! Reports saved as parsed_logs.csv and log_summary.csv")
