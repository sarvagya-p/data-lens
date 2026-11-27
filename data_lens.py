import csv

def load_csv(path):
    """Read a CSV file and return a list of row dicts."""
    with open(path, newline="") as f:
        reader = csv.DictReader(f)
        return list(reader)

if __name__ == "__main__":
    rows = load_csv("data/StudentsPerformance.csv")
    print(len(rows))
    print(rows[0])
