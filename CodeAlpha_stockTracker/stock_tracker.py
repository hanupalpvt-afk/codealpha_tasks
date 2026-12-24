
import csv

# Predefined stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 420,
    "AMZN": 190,
    "NVDA": 120
}

# Store portfolio details
portfolio = {}

total_investment = 0

print("\n===================================")
print("      STOCK PORTFOLIO TRACKER")
print("===================================")

print("\nAvailable Stocks:")

for stock, price in stock_prices.items():
    print(f"{stock}: ${price}")

# Take user input
while True:

    stock_name = input(
        "\nEnter stock name (or 'done' to finish): "
    ).strip().upper()

    if stock_name == "DONE":
        break

    if stock_name not in stock_prices:
        print("Stock not available. Please try again.")
        continue

    try:
        quantity = int(
            input("Enter quantity: ")
        )

        if quantity <= 0:
            print("Quantity must be greater than zero.")
            continue

    except ValueError:
        print("Please enter a valid number.")
        continue

    # Calculate investment
    price = stock_prices[stock_name]
    investment = price * quantity

    # Add quantity if stock already exists
    portfolio[stock_name] = (
        portfolio.get(stock_name, 0) + quantity
    )

    total_investment += investment

    print(f"{quantity} shares of {stock_name} added.")
    print(f"Investment: ${investment}")


# Display portfolio
print("\n===================================")
print("          PORTFOLIO SUMMARY")
print("===================================")

if portfolio:

    print("\nStock\tPrice\tQuantity\tTotal")

    for stock, quantity in portfolio.items():

        price = stock_prices[stock]
        value = price * quantity

        print(
            f"{stock}\t${price}\t{quantity}\t\t${value}"
        )

    print("\nTotal Investment: $", total_investment)

    # Save portfolio to CSV
    with open(
        "portfolio.csv",
        "w",
        newline=""
    ) as file:

        writer = csv.writer(file)

        writer.writerow([
            "Stock Name",
            "Price",
            "Quantity",
            "Total Investment"
        ])

        for stock, quantity in portfolio.items():

            price = stock_prices[stock]
            value = price * quantity

            writer.writerow([
                stock,
                price,
                quantity,
                value
            ])

    print("\nPortfolio saved successfully!")
    print("File: portfolio.csv")

else:
    print("\nNo stocks were added.")

print("\nThank you for using Stock Portfolio Tracker!")
