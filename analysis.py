"""
 Loading the data
"""


import csv
with open("data/kenya_retail_sales.csv", newline="") as f:
   reader = csv.DictReader(f)
   rows = list(reader)   # a list of dictionaries, one per order
print("Total orders:", len(rows))
print("First order:", rows[0])



"""
The 15 Python Questions
Reading & counting
"""

"""
QN.1 How many orders are in the dataset?
"""

print("Number of order: ", len(rows))


"""
QN.2 Print the column names (the keys of the first row).
"""

print("Columns:", list(rows[0].keys()))



"""
QN.3 How many unique counties appear in the data?
"""

counties = set()

for row in rows:
   counties.add(row["county"])

print("Unique Counties: ", len(counties))

print(counties)

"""
QN.4 List all the distinct product categories
"""

categories = set()

for row in rows:
   categories.add(row["category"])


print("Distict Category:", len(categories))

print(categories)


"""
Loops, totals & conditions
"""

"""
QN.5 What is the total revenue (sum of quantity × unit_price)?
"""

total_revenue = 0.0

for row in rows:
   quantity = int(row["quantity"])
   unit_price = float(row["unit_price"])

   order_total = quantity * unit_price
   total_revenue += order_total

print(f"Total revenue: KES {total_revenue:,.2f}")


"""
QN.6 What is the average order value?
"""


print(f"Total revenue: KES {total_revenue:,.2f}")

print(f"Number of orders: {len(rows)}")

print(f"Average Order Value: KES {total_revenue/len(rows):,.2f}")

"""
QN.7 How many orders were paid with M-Pesa?
"""

mpesa_count = 0

for row in rows:
   if row["payment_method"] == "M-Pesa":
      mpesa_count += 1

print("Orders paid with Mpesa:", mpesa_count)

"""
QN.8 How many orders had a quantity of 5 or more?
"""

quantity_of_5 = 0

for row in rows:
   if int(row["quantity"]) >= 5:
      quantity_of_5 += 1

print("Orders which have a quantity of 5 or more: ", quantity_of_5)

"""
QN.9 What is the most expensive single order (by total value), and who made it?
"""

max_total = -1.0
top_order = None

for row in rows:
   quantity = int(row["quantity"])
   unit_price = float(row["unit_price"])

   order_total = quantity * unit_price

   if order_total > max_total:
      max_total = order_total
      top_order = row


if top_order is not None:
   print(f"Top Order ID: {top_order['order_id']}")
   print(f"Customer: {top_order['customer_name']}")
   print(f"Product: {top_order['product']} (Qty: {top_order['quantity']})")
   print(f"Order Total: KES {max_total:,.2f}")


"""
Dictionaries / grouping
"""

"""
QN.10 Count the number of orders per county (use a dictionary).
"""

order_per_county = {}

for row in rows:
   county = row["county"]
   order_per_county[county] = order_per_county.get(county, 0) + 1

print("Orders per county:", order_per_county)

"""
QN.11 Count the number of orders per payment method.
"""

order_per_payment_method = {}

for row in rows:
    payment_method = row["payment_method"]
    order_per_payment_method[payment_method] = order_per_payment_method.get(payment_method, 0) + 1


print("Orders per payment method:", order_per_payment_method)

"""

QN.12 What is the total revenue per category?
"""

revenue_per_category = {}


for row in rows:
   category = row["category"]
   quantity = int(row['quantity'])
   unit_price = float(row["unit_price"])

   revenue_per_category[category] = revenue_per_category.get(category, 0.0) + (quantity * unit_price)

print("Total revenue per category:", revenue_per_category)

"""
QN.13 Which product was sold the most times (by number of orders)?
"""


orders_per_product = {}

for row in rows:
   product = row["product"]
   orders_per_product[product] = orders_per_product.get(product, 0) + 1


top_product = None
max_orders = -1

for product, count in orders_per_product.items():
   if count > max_orders:
      max_orders = count
      top_product = product 


if top_product is not None:
   print(f"Most ordered product: {top_product} ({max_orders} orders)")


"""
Functions & dates
"""

"""
QN 14. Write a function `revenue for category(rows, category)` that returns the total revenue for any category you pass in .Test it with `Groceries`.
"""

def revenue_for_category(rows,category):
   target = category
   total = 0.0

   for row in rows:
      row_category = row["category"]
      if row_category == target:
         quantity = int(row["quantity"])
         unit_price = float(row["unit_price"])
         total += quantity * unit_price

   return total

groceries_revenue = revenue_for_category(rows, "Groceries")
print(f"Groceries revenue: KES {groceries_revenue:,.2f}")

"""
QN 15. Count the number of orders per month (use the `YYYY-MM` part of order_date). Which month had the most order?
"""


orders_per_month = {}

for row in rows:
    month = row["order_date"].strip()[:7]
    orders_per_month[month] = orders_per_month.get(month, 0) + 1

top_month = None
max_orders = -1

for month, count in orders_per_month.items():
    if count > max_orders:
        max_orders = count
        top_month = month

for month in sorted(orders_per_month):
    print(f"{month}: {orders_per_month[month]} orders")

if top_month is not None:
    print(f"Month with the most orders: {top_month} ({max_orders} orders)")