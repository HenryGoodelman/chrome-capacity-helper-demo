#!/usr/bin/env python3
import csv
from datetime import date
from dateutil import parser

INPUT_CSV = 'sample_records.csv'
OUTPUT_CSV = 'records_review.csv'

def analyze_records(input_path=INPUT_CSV, output_path=OUTPUT_CSV):
    today = date.today()
    results = []

    with open(input_path, newline='', encoding='utf-8') as f_in:
        reader = csv.DictReader(f_in)
        for row in reader:
            try:
                last_dt = parser.parse(row.get('last_update', '')).date()
            except Exception:
                # If parsing fails, treat as very old so it gets flagged
                last_dt = date(1970, 1, 1)

            age_days = (today - last_dt).days
            flagged = 'yes' if age_days >= 365 else 'no'

            results.append({
                'record_id': row.get('record_id', ''),
                'entry_label': row.get('entry_label', ''),
                'last_update': row.get('last_update', ''),
                'age_days': str(age_days),
                'flagged_for_review': flagged,
            })

    with open(output_path, 'w', newline='', encoding='utf-8') as f_out:
        fieldnames = ['record_id', 'entry_label', 'last_update', 'age_days', 'flagged_for_review']
        writer = csv.DictWriter(f_out, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(results)


def main():
    analyze_records()
    print(f'Wrote review CSV: {OUTPUT_CSV}')


if __name__ == '__main__':
    main()
