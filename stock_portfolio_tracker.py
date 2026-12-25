# Stock Portfolio Tracker

stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 420,
    "AMZN": 190
}

portfolio = {}

print("===== STOCK PORTFOLIO TRACKER =====")

print("\nAvailable Stocks:")

for stock, price in stock_prices.items():
    print(stock, ":", price)

while True:

    stock = input("\nEnter stock name (or done): ").upper()

    if stock == "DONE":
        break

    if stock not in stock_prices:
        print("Stock not available!")
        continue

    quantity = int(input("Enter quantity: "))

    if quantity <= 0:
        print("Quantity must be greater than zero!")
        continue

    portfolio[stock] = portfolio.get(stock, 0) + quantity

total = 0

print("\n===== PORTFOLIO SUMMARY =====")

for stock, quantity in portfolio.items():

    value = stock_prices[stock] * quantity

    print(stock, "=", quantity, "shares =", value)

    total += value

print("\nTotal Investment =", total)

# Save result in file

with open("portfolio.txt", "w") as file:
    file.write("Stock Portfolio Summary\n")

    for stock, quantity in portfolio.items():
        value = stock_prices[stock] * quantity
        file.write(f"{stock}: {quantity} shares = ${value}\n")

    file.write(f"Total Investment = ${total}\n")

print("\nPortfolio saved successfully!")
