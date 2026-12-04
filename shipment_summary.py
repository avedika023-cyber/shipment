import csv


# Read the orders from the CSV file.
def read_orders(filename):
    orders = []

    with open(filename, "r", newline="", encoding="utf-8-sig") as file:
        reader = csv.reader(file)

        # Skip the header row.
        next(reader, None)

        for row in reader:
            if len(row) >= 6:
                orders.append({
                    "order_id": row[0].strip(),
                    "warehouse": row[1].strip(),
                    "item": row[2].strip(),
                    "quantity": row[3].strip(),
                    "unit_price": row[4].strip(),
                    "status": row[5].strip()
                })

    return orders


# Calculate shipped revenue for each warehouse.
def calculate_shipped_revenue(orders):
    revenue = {
        "Chennai": 0,
        "Madurai": 0,
        "Pune": 0
    }

    for order in orders:
        if order["status"] == "Shipped":
            warehouse = order["warehouse"]
            quantity = int(order["quantity"])
            unit_price = int(order["unit_price"])

            revenue[warehouse] += quantity * unit_price

    return revenue


# Count pending orders for each warehouse.
def count_pending_orders(orders):
    pending = {
        "Chennai": 0,
        "Madurai": 0,
        "Pune": 0
    }

    for order in orders:
        if order["status"] == "Pending":
            warehouse = order["warehouse"]
            pending[warehouse] += 1

    return pending


# Count cancelled orders.
def count_cancelled_orders(orders):
    count = 0

    for order in orders:
        if order["status"] == "Cancelled":
            count += 1

    return count


# Find the warehouse with the most pending orders.
def find_most_pending_warehouse(pending):
    warehouse = max(pending, key=pending.get)
    return warehouse, pending[warehouse]


# Create the summary.
def create_summary(orders):
    revenue = calculate_shipped_revenue(orders)
    pending = count_pending_orders(orders)
    cancelled = count_cancelled_orders(orders)

    warehouse, pending_count = find_most_pending_warehouse(pending)

    lines = ["Shipped revenue by warehouse:"]

    # Show warehouses in alphabetical order.
    for warehouse in sorted(revenue):
        lines.append(f"{warehouse}: Rs {revenue[warehouse]}")

    lines.append(f"Orders cancelled: {cancelled}")

    lines.append(
        f"Warehouse with most pending orders: "
        f"{warehouse} ({pending_count})"
    )

    total_revenue = sum(revenue.values())

    lines.append(f"Total shipped revenue: Rs {total_revenue}")

    return lines


# Read orders.csv.
orders = read_orders("orders.csv")

# Create the summary.
summary_lines = create_summary(orders)

# Print the summary.
for line in summary_lines:
    print(line)

# Save the summary to summary.txt.
with open("summary.txt", "w", encoding="utf-8") as file:
    for line in summary_lines:
        file.write(line + "\n")
