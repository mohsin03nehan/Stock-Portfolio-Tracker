import csv

# ---------------------------------------------------------------------
# Database of Stock Prices
# ---------------------------------------------------------------------
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 140,
    "MSFT": 320,
    "AMZN": 130
}

# ---------------------------------------------------------------------
# Function to get stock input safely
# ---------------------------------------------------------------------
def get_stock_input():
    stock = input("Enter stock name: ").upper().strip()
    return stock

def get_quantity():
    while True:
        try:
            qty = int(input("Enter quantity: "))
            if qty > 0:
                return qty
            else:
                print("Quantity must be greater than 0.")
        except ValueError:
            print("Invalid input! Please enter a number.")

# ---------------------------------------------------------------------
# Main Program
# ---------------------------------------------------------------------
print("=== Stock Portfolio Tracker ===")

portfolio = []
total_investment = 0

n = get_quantity()

for i in range(n):
    print(f"\nStock {i+1}:")

    stock_name = get_stock_input()

    if stock_name in stock_prices:
        qty = get_quantity()
        price = stock_prices[stock_name]
        total = price * qty

        portfolio.append([stock_name, qty, price, total])
        total_investment += total

        print(f"Added: {stock_name} | Qty: {qty} | Price: {price} | Total: {total}")
    else:
        print("Stock not found in database!")

# ---------------------------------------------------------------------
# Summary Output
# ---------------------------------------------------------------------
print("\n===== PORTFOLIO SUMMARY =====")
print("Stock | Qty | Price | Total")

for item in portfolio:
    print(item[0], "|", item[1], "|", item[2], "|", item[3])

print("\nTOTAL INVESTMENT:", total_investment)

# ---------------------------------------------------------------------
# Save to CSV File (Professional level)
# --------------------------------------------------------------------------
save = input("\nDo you want to save report to CSV? (yes/no): ").lower()

if save == "yes":
    with open("portfolio_report.csv", "w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow(["Stock", "Quantity", "Price", "Total"])

        for item in portfolio:
            writer.writerow(item)

        writer.writerow([])
        writer.writerow(["Total Investment", "", "", total_investment])

    print("Report saved as portfolio_report.csv")