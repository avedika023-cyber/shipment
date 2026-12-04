import csv


# Read the orders from the CSV file.
def read_orders(filename):
    orders = []

    with open(filename, "r", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            orders.append(row)

    return orders


# Calculate shipped revenue for each warehouse.
def calculate_shipped_revenue(orders):
    revenue = {}

    for order in orders:
        if order["status"] == "Shipped":
            warehouse = order["warehouse"]
            amount = int(order["quantity"]) * int(order["unit_price"])

            if warehouse not in revenue:
                revenue[warehouse] = 0

            revenue[warehouse] += amount

    return revenue


# Count pending orders for each warehouse.
def count_pending_orders(orders):
    pending = {}

    for order in orders:
        if order["status"] == "Pending":
            warehouse = order["warehouse"]

            if warehouse not in pending:
                pending[warehouse] = 0

            pending[warehouse] += 1

    return pending


# Count all cancelled orders.
def count_cancelled_orders(orders):
    count = 0

    for order in orders:
        if order["status"] == "Cancelled":
            count += 1

    return count


# Find the warehouse with the most pending orders.
def find_most_pending_warehouse(pending):
    if not pending:
        return "", 0

    warehouse = max(pending, key=pending.get)
    return warehouse, pending[warehouse]


# Create the summary lines.
def create_summary(orders):
    revenue = calculate_shipped_revenue(orders)
    pending = count_pending_orders(orders)
    cancelled = count_cancelled_orders(orders)

    most_pending_warehouse, most_pending_count = find_most_pending_warehouse(pending)

    lines = ["Shipped revenue by warehouse:"]

    for warehouse in sorted(revenue):
        lines.append(f"{warehouse}: Rs {revenue[warehouse]}")

    lines.append(f"Orders cancelled: {cancelled}")
    lines.append(
        f"Warehouse with most pending orders: "
        f"{most_pending_warehouse} ({most_pending_count})"
    )

    total_revenue = sum(revenue.values())
    lines.append(f"Total shipped revenue: Rs {total_revenue}")

    return lines


# Read the orders from orders.csv.
orders = read_orders("orders.csv")

# Create the final summary.
summary_lines = create_summary(orders)

# Print the summary to the screen.
for line in summary_lines:
    print(line)

# Save the same summary to summary.txt.
with open("summary.txt", "w") as file:
    for line in summary_lines:
        file.write(line + "\n")
