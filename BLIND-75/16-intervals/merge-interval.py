class Solution:
    def merge(self, intervals):
        intervals.sort()

        result = []

        for start, end in intervals:

            # Check if intervals overlap
            if result and start <= result[-1][1]:

                # Merge intervals
                result[-1][1] = max(result[-1][1], end)

            else:
                result.append([start, end])

        return result