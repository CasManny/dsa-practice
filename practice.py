def decodeWays(s):
    n = len(s)
    dp = [0] * (n+ 1)
    dp[n] = 1 

    for i in range(n -1, -1, -1):
        if s[i] != "0":
            dp[i]