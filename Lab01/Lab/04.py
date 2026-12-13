# User input and currency conversion
EXCHANGE_RATE = 4100
amount_usd = float(input("Input amount in USD: "))
amount_riel = amount_usd * EXCHANGE_RATE

print(f"Total amount: {amount_riel:,.2f} KHR")
