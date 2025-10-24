from typing import List

def ways_to_make_change(total: int) -> int:
    coins = [200, 100, 50, 20, 10, 5, 2, 1]
    cache = {}

    def helper(total: int, index: int) -> int:
        key = (total, index)
        if key in cache:
            return cache[key]
        if total == 0:
            return 1
        if total < 0 or index == len(coins):
            return 0

        # include current coin
        include = helper(total - coins[index], index)
        # skip current coin
        exclude = helper(total, index + 1)

        cache[key] = include + exclude
        return cache[key]

    return helper(total, 0)
