class Solution:
    def setZeroes(self, matrix):

        rows = set()
        cols = set()

        # Step 1: Find all original zeros
        for r in range(len(matrix)):
            for c in range(len(matrix[0])):

                if matrix[r][c] == 0:
                    rows.add(r)
                    cols.add(c)

        # Step 2: Set affected rows to zero
        for r in range(len(matrix)):
            for c in range(len(matrix[0])):

                if r in rows or c in cols:
                    matrix[r][c] = 0
        return matrix 

matrix = [
    [1, 1, 1],
    [1, 0, 1],
    [1, 1, 1]
]

sol = Solution()
print(sol.setZeroes(matrix))

