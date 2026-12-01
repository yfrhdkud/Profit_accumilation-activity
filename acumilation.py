def total_profit(n):
    prices = [1,n,1,n,1]
    profit = 0
    for i in range(1, len(prices)):
        if prices[i] > prices[i-1]:
            profit += prices[i] - prices[i-1]
    return profit

n = int(input("Enter a number: "))
guess = input(f"What is the total profit of {n}?: ")
print(f"Total profit = {total_profit(n)}, your guess: {guess}")