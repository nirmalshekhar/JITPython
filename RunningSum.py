transactions = list(map(int, input("Enter transactions separated by space: ").split()))

running_sum = []
current = 0
for t in transactions:
    current += t
    running_sum.append(current)

print("Transactions:", transactions)
print("Running sum:", running_sum)
