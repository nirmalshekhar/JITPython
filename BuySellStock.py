def max_profit(prices):
    max_p = 0
    n = len(prices)
    for i in range(n):
        for j in range(i + 1, n):
            profit = prices[j] - prices[i]
            if profit > max_p:
                max_p = profit
    return max_p

prices = list(map(int, input("Enter prices separated by space: ").split()))
print("Maximum profit:", max_profit(prices))
