stock = {"popcorn": 6, "juice": 9, "nachos": 5, "candy": 8}


def read_amount(text):
    cleaned = text.strip()
    if not cleaned.isdigit():
        raise ValueError("amount must be a whole number")
    amount = int(cleaned)
    if amount < 1 or amount > 10:
        raise ValueError("amount must be from 1 to 10")
    return amount


def sell(stock, snack, amount):
    left = stock[snack]
    if amount > left:
        raise ValueError(f"only {left} left")
    stock[snack] = left - amount


def handle_line(stock, line):
    if line.count(":") != 1:
        raise ValueError("use the format 'snack: amount'")
    raw_snack, raw_amount = line.split(":")
    snack = raw_snack.strip().lower()
    amount = read_amount(raw_amount)
    sell(stock, snack, amount)
    sale_record = (snack, amount)
    return sale_record


stock_copy = stock.copy()
sold = {}
accepted = 0
rejected = 0

while True:
    sale = input("Enter a sale: ")
    if sale.strip().lower() == "done":
        break

    try:
        sale_record = handle_line(stock_copy, sale)
        snack, amount = sale_record
    except ValueError as error:
        rejected += 1
        print(f"{sale} -> {error}")
    except KeyError as error:
        rejected += 1
        print(f"{sale} -> unknown snack {error}")
    else:
        sold[snack] = sold.get(snack, 0) + amount
        accepted += 1
        print(f"{sale} -> sold")

print(f"Accepted sales: {accepted}")
print(f"Rejected sales: {rejected}")

if len(sold) == 0:
    print("Sold: none")
else:
    print("Sold:")
    for snack, portions in sold.items():
        print(f"  {snack}: {portions}")

    best_snack = ""
    best_portions = 0
    for snack, portions in sold.items():
        if portions > best_portions:
            best_portions = portions
            best_snack = snack
    print(f"Best seller: {best_snack} ({best_portions} portions)")

out_of_stock = []
for snack, left in stock_copy.items():
    if left == 0:
        out_of_stock.append(snack)

if len(out_of_stock) == 0:
    print("Out of stock: none")
else:
    print(f"Out of stock: {', '.join(out_of_stock)}")
