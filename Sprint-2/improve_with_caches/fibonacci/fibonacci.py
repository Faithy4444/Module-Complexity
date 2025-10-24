def fibonacci(n):
    cache = {}

    def helper(n):
        if n in cache:
            return cache[n]
        if n <= 1:
            result = n
        else:
            result = helper(n - 1) + helper(n - 2)
        cache[n] = result
        return result

    return helper(n)
