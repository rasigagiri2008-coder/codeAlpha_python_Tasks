
# Stock Portfolio Tracker

stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 420
}

total_investment = 0

print("Welcome to Stock Portfolio Tracker!")

while True:
    stock_name = input("Enter stock name (or done to finish): ").upper()

    if stock_name == "DONE":
        break

    if stock_name in stock_prices:
        quantity = int(input("Enter quantity: "))

        investment = stock_prices[stock_name] * quantity

        total_investment = total_investment + investment

        print("Stock:", stock_name)
        print("Price:", stock_prices[stock_name])
        print("Quantity:", quantity)
        print("Investment:", investment)

    else:
        print("Stock not available!")

print("Total Investment:", total_investment)
print("Thank you!")
