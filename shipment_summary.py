import csv


# Read the orders from the CSV file.
def read_orders(filename):
    orders = []

    with open(filename, "r", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            if row and row.get("order_id"):
                orders.append(row)

    return orders


# Calculate shipped revenue for each warehouse.
def calculate_shipped_revenue(orders):
    revenue = {
        "Chennai": 0,
        "Madurai": 0,
        "Pune": 0
    }

    for order in orders:
        status = order.get("status", "").strip()

        if status == "Shipped":
            warehouse = order.get("warehouse", "").strip()
            quantity = int(order.get("quantity", 0))
            unit_price = int(order.get("unit_price", 0))

            if warehouse in revenue:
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
        status = order.get("status", "").strip()

        if status == "Pending":
            warehouse = order.get("warehouse", "").strip()

            if warehouse in pending:
                pending[warehouse] += 1

    return pending


# Count the cancelled orders.
def count_cancelled_orders(orders):
    count = 0

    for order in orders:
        status = order.get("status", "").strip()

        if status == "Cancelled":
            count += 1

    return count


# Find the warehouse with the most pending orders.
def find_most_pending_warehouse(pending):
    warehouse = max(pending, key=pending.get)
    return warehouse, pending[warehouse]


# Create the final summary.
def create_summary(orders):
    revenue = calculate_shipped_revenue(orders)
    pending = count_pending_orders(orders)
    cancelled = count_cancelled_orders(orders)

    warehouse, pending_count = find_most_pending_warehouse(pending)

    lines = ["Shipped revenue by warehouse:"]

    # Show warehouses in alphabetical order.
    for warehouse_name in sorted(revenue):
        lines.append(
            f"{warehouse_name}: Rs {revenue[warehouse_name]}"
        )

    lines.append(f"Orders cancelled: {cancelled}")

    lines.append(
        f"Warehouse with most pending orders: "
        f"{warehouse} ({pending_count})"
    )

    total_revenue = sum(revenue.values())

    lines.append(f"Total shipped revenue: Rs {total_revenue}")

    return lines


# Read the orders from orders.csv.
orders = read_orders("orders.csv")

# Create the final summary.
summary_lines = create_summary(orders)

# Print the summary.
for line in summary_lines:
    print(line)

# Save the summary to summary.txt.
with open("summary.txt", "w") as file:
    for line in summary_lines:
        file.write(line + "\n")
