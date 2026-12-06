def setZeroes(matrix):
    row = set()
    col = set()

    ROWS= len(matrix)
    COLS = len(matrix[0])

    for r in range(ROWS):
        for c in range(COLS):
            if matrix[r][c] == 0:
                row.add(r)
                col.add(c)


    for r in range(ROWS):
        for c in range(COLS):
            if r in row or c in col:
                matrix[r][c] = 0 


    