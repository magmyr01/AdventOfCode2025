from pathlib import Path

instructions = Path("TextFile.txt").read_text()
instructionsSplitted: list[str] = instructions.split("\n")

rows : list[list[str]] = list()
for row in instructionsSplitted:
    rows.append(list(row))

# Find initial beam position
initialBeamPos = 0
for x in range(0, len(rows[0])):
    if rows[0][x] == "S":
        initialBeamPos = x

maxDepth: int = len(rows)
maxWidth: int = len(rows[0])


splittedTimes: int = 0
currentBeams: set[int] = set()
currentBeams.add(initialBeamPos)
nextBeams: set[int] = set()

for row in rows[1:]:
    current = sorted(currentBeams)
    for beam in currentBeams:
        if row[beam] == "^":
            splittedTimes += 1
            left = beam - 1
            right = beam + 1
            if left >= 0:
                nextBeams.add(left)
            if right < maxWidth:
                nextBeams.add(right)
        elif row[beam] == ".":
            row[beam] = "|"
            nextBeams.add(beam)
    currentBeams = set(nextBeams)
    nextBeams.clear()


for row in rows:
    print(''.join(row))
    
print(str(splittedTimes))