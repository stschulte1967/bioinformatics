import sys

# Please do not remove package declarations because these are used by the autograder.

# Insert your change function here, along with any subroutines you need
def change(money: int, coins: list[int]) -> int:
    """
    Return the minimum number of coins needed to make money.

    Return -1 when money cannot be made with the supplied coins.
    Raise ValueError for a negative amount or invalid coin values.
    """
    if money < 0:
        raise ValueError("money must be non-negative")
    if not coins:
        return -1
    if any(coin <= 0 for coin in coins):
        raise ValueError("coin values must be positive")

    impossible = money + 1
    max_coin = max(coins)
    result: list[int] = [0] + [impossible] * max_coin

    for m in range(1, money + 1):
        min_value = money + 1
        for coin in coins:
            if m >= coin:
                if result[(m - coin) % max_coin] + 1 < min_value:
                    min_value = result[(m - coin) % max_coin] + 1
        result[(m % max_coin)] = min_value

    return -1 if result[money % max_coin] == impossible else result[money % max_coin]

