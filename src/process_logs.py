import pandas as pd
import sys
from pathlib import Path

def read_and_validate(input_file):
    """Read and validate data"""
    if not Path(input_file).exists():
        print(f"Error: file {input_file} does not exist.")
        sys.exit(1)

    df = pd.read_csv(input_file)

    # Validation: keep only rows with positive numeric duration_ms
    df['duration_ms'] = pd.to_numeric(df['duration_ms'], errors='coerce')
    df = df[df['duration_ms'] > 0].dropna(subset=['duration_ms'])

    return df

def generate_summary(df):
    """Generate summary for each service"""
    summary = df.groupby('service').agg(
        total_events=('service', 'count'),
        error_events=('level', lambda x: (x == 'ERROR').sum()),
        avg_duration_ms=('duration_ms', 'mean')
    ).round(2).reset_index()

    return summary

def write_output(output_file, summary):
    """Write output"""
    Path(output_file).parent.mkdir(parents=True, exist_ok=True)
    summary.to_csv(output_file, index=False)
    print(f"Output saved to {output_file}.")

if __name__ == '__main__':
    input_path = 'data/events.csv'
    output_path = 'output/daily_summary.csv'

    df = read_and_validate(input_path)
    if df.empty:
        print("No valid data found.")
        sys.exit(1)

    summary = generate_summary(df)
    write_output(output_path, summary)
