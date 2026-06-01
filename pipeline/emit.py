import csv
from datetime import datetime

def save_count(count):
    with open("../data/customer_counts.csv", "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([datetime.now(), count])