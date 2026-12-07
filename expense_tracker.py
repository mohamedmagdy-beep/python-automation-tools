import csv, os
FILE = "expenses.csv"
def add_expense(item, amount):
    with open(FILE, "a", newline="") as f:
        csv.writer(f).writerow([item, amount])
    print("Saved!")
def show_total():
    total = 0
    if os.path.exists(FILE):
        with open(FILE) as f:
            for row in csv.reader(f):
                total += float(row[1])
    print(f"Total: {total} EGP")
add_expense(input("Item: "), float(input("Amount: ")))
show_total()
