import csv

def process_task2(file_path):
    results = []

    with open(file_path, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)

        for row in reader:
            severity = "URGENT" if row["priority"] == "High" else "Normal"

            results.append({
                "ticket": row["ticket_id"],
                "issue": row["issue"],
                "severity": severity
            })

    return results

if __name__ == "__main__":
    data = process_task2("data/task2/sample_task2_data.csv")

    for item in data:
        print(item)