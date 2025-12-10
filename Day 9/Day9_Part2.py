from pathlib import Path
import time

start = time.perf_counter()
instructions: str = Path("TextFile.txt").read_text()
instructionsSplitted: list[str] = instructions.split("\n")

# create list with all coordinates (x, y)
coordinates: list[list[int]] = list()
for coordinate in instructionsSplitted:
    crnt = coordinate.split(",")
    coordinates.append([int(crnt[0]), int(crnt[1])])

areas: list[int] = list()
largestArea: int = 0
for iterator1 in range(0, len(coordinates)):
    for iterator2 in range(iterator1 + 1, len(coordinates)):
        if iterator1 == iterator2 or coordinates[iterator1][0] == coordinates[iterator2][0] or coordinates[iterator1][1] == coordinates[iterator2][1]:
            continue
        
        currentArea = abs(coordinates[iterator1][0] - coordinates[iterator2][0] + 1) * abs(coordinates[iterator1][1] - coordinates[iterator2][1] + 1)
        areas.append(currentArea)
        if currentArea > largestArea:
            largestArea = currentArea

print(max(areas))
print(str(largestArea))
end = time.perf_counter()
print(f"{(end - start) * 1000:.3f} ms")