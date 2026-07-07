stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140
}
portfolio = {}
print("===== Stock Portfolio Tracker =====")
n = int(input("Enter the number of stocks you purchased: "))
for i in range(n):
    stock_name = input("\nEnter stock name (AAPL, TSLA, GOOGL): ").upper()

    if stock_name in stock_prices:
        quantity = int(input("Enter quantity purchased: "))
        portfolio[stock_name] = quantity
    else:
        print("Stock not available!")
total_value = 0
print("\n===== Portfolio Summary =====")
for stock, quantity in portfolio.items():
    price = stock_prices[stock]
    value = price * quantity
    total_value += value
    print("Stock:", stock)
    print("Price per Share: $", price)
    print("Quantity:", quantity)
    print("Investment Value: $", value)
    print()
print("Total Investment Value: $", total_value)
txt_file = open("portfolio.txt", "w")
txt_file.write("Portfolio Summary\n")
txt_file.write("----------------------------\n")
for stock, quantity in portfolio.items():
    price = stock_prices[stock]
    value = price * quantity
    txt_file.write(f"Stock: {stock}\n")
    txt_file.write(f"Price: ${price}\n")
    txt_file.write(f"Quantity: {quantity}\n")
    txt_file.write(f"Investment Value: ${value}\n\n")
txt_file.write(f"Total Investment Value: ${total_value}")
txt_file.close()
csv_file = open("portfolio.csv", "w")
csv_file.write("Stock,Price,Quantity,Investment Value\n")
for stock, quantity in portfolio.items():
    price = stock_prices[stock]
    value = price * quantity
    csv_file.write(f"{stock},{price},{quantity},{value}\n")
csv_file.write(f"\nTotal,,,${total_value}")
csv_file.close()
print("\nPortfolio saved successfully!")
print("Files created:")
print("1. portfolio.txt")
print("2. portfolio.csv")