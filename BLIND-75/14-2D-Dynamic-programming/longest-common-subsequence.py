def longest_common_subsequence(text1: str, text2: str) -> int:
    m, n = len(text1), len(text2)
    
    # Initialize a 2D array with 0s
    # Size: (m + 1) x (n + 1)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    
    # Build the dp table from the bottom up
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if text1[i - 1] == text2[j - 1]:
                # If characters match, take the diagonal value + 1
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                # If they don't match, take the maximum of top or left cell
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
    print(dp)
                
    # The bottom-right corner holds the length of the LCS
    return dp[m][n]

# Example usage:
t1 = "abcde"
t2 = "ace"
print(f"LCS Length: {longest_common_subsequence(t1, t2)}")  # Output: 3
