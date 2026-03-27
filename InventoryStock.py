n = int(input())
stock=list(map(int,input().split()))
total = 0
max_val = stock[0]
max_idx = 0
min_val = stock[0]
min_idx = 0

for i in range(len(stock)):
    total += stock[i]

    if stock[i] > max_val:
        max_val = stock[i]
        max_idx = i

    if stock[i] < min_val:
        min_val = stock[i]
        min_idx = i

avg = total / n

print("Total stock:", total)
print("Highest:", max_val, "(Index:", max_idx, ")")
print("Lowest:", min_val, "(Index:", min_idx, ")")
print("Average:", round(avg, 2))