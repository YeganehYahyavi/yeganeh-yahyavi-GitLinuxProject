import csv
import sys
from pathlib import Path
#this is an small change in new branch feature/log-processor

def read_and_validate(input_file):
    if not Path(input_file).exists():
        print(f"error : file {input_file} has not been found.")
        sys.exit(1)

    valid_rows = []
    with open(input_file, 'r') as f:
        reader = csv.DictReader(f)
        for row in reader:
            try:
                duration = int(row['duration_ms'])
                if duration > 0:
                    valid_rows.append(row)
            except (ValueError, KeyError):
                continue

    return valid_rows


def generate_summary(rows):

    summary = {}

    for row in rows:
        service = row['service']
        level = row['level']
        duration = int(row['duration_ms'])

        if service not in summary:
            summary[service] = {
                'total_events': 0,
                'error_events': 0,
                'total_duration': 0
            }

        summary[service]['total_events'] += 1
        summary[service]['total_duration'] += duration

        if level == 'ERROR':
            summary[service]['error_events'] += 1


    result = []
    for service, stats in summary.items():
        avg_duration = stats['total_duration'] / stats['total_events']
        result.append({
            'service': service,
            'total_events': stats['total_events'],
            'error_events': stats['error_events'],
            'avg_duration_ms': round(avg_duration, 2)
        })

    return result


def write_output(output_file, summary_data):
    with open(output_file, 'w', newline='') as f:
        fieldnames = ['service', 'total_events', 'error_events', 'avg_duration_ms']
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(summary_data)

    print(f"the output {output_file} has been saved.")


if __name__ == '__main__':
    input_path = 'data/events.csv'
    output_path = 'output/daily_summary.csv'

    rows = read_and_validate(input_path)
    if not rows:
        print("no valid data has been found")
        sys.exit(1)

    summary = generate_summary(rows)
    write_output(output_path, summary)
