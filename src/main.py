import csv 
from summarizer import summarize_ticket

def run():
    with open("data/sample_tickets.csv", newline="", encoding="utf-8") as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            print(f"\nTicket ID: {row['ticket_id']}")
            summary = summarize_ticket(row["ticket_text"])
            for key, value in summary.items():
                print(f"{key}: {value}")

if __name__ == "__main__":
    run()