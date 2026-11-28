def climbStairs(n: int) -> int:  # Bottom-up DP approach
    # Base case: if there are 1 or 2 steps, the number of ways equals n itself
    if n <= 2:
        return n
    
    # Initialize DP array of size n+1 (indexing from 0 to n)
    dp = [0] * (n + 1)
    # Base initialization:

    # dp[1] = 1 way to climb 1 step
    # dp[2] = 2 ways to climb 2 steps (1+1 or 2)

    dp[1], dp[2] = 1, 2
    
    # Fill the DP table from step 3 up to n
    for i in range(3, n + 1): 
        # Recurrence relation:
        # Ways to reach step i = ways to reach (i-1) + ways to reach (i-2)
        dp[i] = dp[i - 1] + dp[i - 2]
    
    # Return the number of ways to reach step n
    return dp[n]


def climbStairsWithTwoVariables(n: int) -> int:  # Optimized space approach
    # Base case: if there are 1 or 2 steps, return n directly
    if n <= 2:
        return n
    
    # Initialize two variables:
    # first = ways to reach step 1
    # second = ways to reach step 2
    first, second = 1, 2
    
    # Iterate from step 3 to n
    for _ in range(3, n + 1):
        # Update variables:
        # new second = ways to reach current step = first + second
        # shift first to previous second
        first, second = second, first + second
    
    # Return ways to reach step n
    return second


def climbStairsMemoization(n: int, memo={}) -> int:  # Top-down recursion + memoization
    # If result for n is already computed, return it from memo
    if n in memo:
        return memo[n]
    
    # Base case: if n is 1 or 2, return n directly
    if n <= 2:
        return n
    
    # Recursive relation:
    # Store result in memo to avoid recomputation
    memo[n] = climbStairsMemoization(n - 1, memo) + climbStairsMemoization(n - 2, memo)
    
    # Return the computed result
    return memo[n]
