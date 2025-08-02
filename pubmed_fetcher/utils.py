import csv
from typing import List, Dict

def save_to_csv(data: List[Dict], filename: str):
    if not data:
        print("No data to save.")
        return

    with open(filename, mode="w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=data[0].keys())
        writer.writeheader()
        writer.writerows(data)