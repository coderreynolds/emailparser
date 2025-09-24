import json
import csv

def export_to_json(data: dict, output_file: str):
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)

def export_to_csv(data: dict, output_file: str):
    with open(output_file, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        for key, value in data.items():
            writer.writerow([key, value])
