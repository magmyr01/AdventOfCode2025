from pathlib import Path

# Read text file and split by rows
instructions = Path("TextFile.txt").read_text()
instructionsSplitted = instructions.split("\n")

def getFirstNum(idRange: list[int]):
    return idRange[0]

# Create list with all ranges
idRanges = list()
iterator: int = 0
while instructionsSplitted[iterator] != "":
    splitted = instructionsSplitted[iterator].split("-")
    idRanges.append([int(splitted[0]), int(splitted[1])])
    iterator += 1
    
# Sort ranges by starting num
idRanges.sort(key=getFirstNum)


idRangesFixed = list()
idRangesFixed.append(idRanges[0])
maxLength: int = len(idRanges)
for x in range(1, maxLength):
    if idRangesFixed[len(idRangesFixed) - 1][1] >= idRanges[x][0]:
        if idRangesFixed[len(idRangesFixed) - 1][1] < idRanges[x][1]:
            idRangesFixed[len(idRangesFixed) - 1][1] = idRanges[x][1]
        # if high limit of previous is greater than the highest limit of the current, don't add current range to idRangesFixed
        else:
            print()
    else:
        idRangesFixed.append(idRanges[x])
        
amountIngredients: int = 0

for rng in idRangesFixed:
    amountIngredients += (rng[1] - rng[0]) + 1
    
print(str(amountIngredients))