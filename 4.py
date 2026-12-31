import numpy as np

b1 = list(map(int, input("Enter 3 days sales for Branch 1: ").split()))
b2 = list(map(int, input("Enter 3 days sales for Branch 2: ").split()))

sales = np.array([b1, b2])

bonus = int(input("Enter festival bonus amount: "))
sales = sales + bonus

print("Sales with Bonus:")
print(sales)

total = np.sum(sales, axis=1)
print("Total Sales per Branch:", total)

avg = np.mean(sales, axis=0)
print("Average Daily Sales:", avg)

high = sales[sales > 1500]
print("High Sales (>1500):", high)

selected = sales[0, [0, 2]]
print("Branch 1 (Day 1 & Day 3):", selected)
