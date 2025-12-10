from pathlib import Path

instructions: str = Path("TextFile.txt").read_text()
splittedInstructions: list[str] = instructions.split("\n")
paperRolls = list()

for inst in splittedInstructions:
    paperRolls.append(list(inst))

rows = len(paperRolls)
cols = len(paperRolls[0])


def fillAdjacent(row: int, col: int, nrRows: int, nrCols: int, mtx: list[list[int]]):
    for x in range(row - 1, row + 2):
        # if index out of bounds, skip
        if x < 0 or x == nrRows:
            continue
        for y in range(col - 1, col + 2):
            # if index out of bounds or index same as current position, skip
            if y < 0 or y == nrCols or x == row and y == col:
                continue
            # add one only if there is a paper roll in position
            if paperRolls[x][y] == "@":
                mtx[x][y] += 1
            
nrRollsRemoved: int = 0

while True:
    rollsRemoved = False
    currentRollsRemoved = 0
    
    # for row in paperRolls:
    #     for col in row:
    #         print(col, end='')
    #     print()
        
    # print("\n")
    # print("\n")
    # print("\n")
    
    # Create matrix (2D array) where we store adjacent paper rolls
    matrix = [[0 for x in range(cols)] for y in range(rows)]

    for row in range(0, rows):
        for col in range(0, cols):
            if paperRolls[row][col] == "@":
                fillAdjacent(row, col, rows, cols, matrix)

    for row in range(0, rows):
        for col in range(0, cols):
            if matrix[row][col] < 4 and paperRolls[row][col] == "@":
                paperRolls[row][col] = "."
                currentRollsRemoved += 1
                rollsRemoved = True
    
    nrRollsRemoved += currentRollsRemoved
    
    if rollsRemoved == False:
        break
            
print(str(nrRollsRemoved))