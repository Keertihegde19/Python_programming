def calculate_bill(units, rate=5):
    bill = units * rate
    return bill


def loyalty_points(months):
    if months == 0:
        return 0
    else:
        return 10 + loyalty_points(months - 1)


units = input("Enter units consumed (space-separated): ")

units = list(map(int, units.split()))

months = int(input("Enter number of active months: "))


high_usage = [u for u in units if u > 300]

all_bills = [calculate_bill(u) for u in units]


points = loyalty_points(months)


print("High Usage Houses (>300 units):", high_usage)

print("All Bills (Rs):", all_bills)

print("Loyalty Points for", months, "months:", points)