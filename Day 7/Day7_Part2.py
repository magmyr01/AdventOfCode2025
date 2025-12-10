import time
from pathlib import Path

start = time.time()
instructions = Path("TextFile.txt").read_text()
instructionsSplitted: list[str] = instructions.split("\n")

rows : list[list[str]] = list()
for row in instructionsSplitted:
    rows.append(list(row))

results : dict[str, int] = dict()

# Find initial beam position
initialBeamPos = 0
for x in range(0, len(rows[0])):
    if rows[0][x] == "S":
        initialBeamPos = x

maxDepth: int = len(rows)
maxWidth: int = len(rows[0])

def followBeam(row: int, col: int) -> int:
    if row >= maxDepth:
        return 1
    elif rows[row][col] == "^":
        if str(row) + str(col) in results:
            return results[str(row) + str(col)]
        else:
            res = followBeam(row + 1, col - 1) + followBeam(row + 1, col + 1)
            results[str(row) + str(col)] = res
            return res
    elif rows[row][col] == ".":
        return followBeam(row + 1, col)
    else:
        return 1

end = time.time()
length = end - start
print(followBeam(1, initialBeamPos))
print(f"Execution time: {(end - start) * 1000:.3f} ms")