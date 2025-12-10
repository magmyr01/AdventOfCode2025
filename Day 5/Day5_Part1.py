from pathlib import Path

instructions = Path("TextFile.txt").read_text()
instructionsSplitted = instructions.split("\n")

def getFirstNum(idRange: list[int]):
    return idRange[0]

idRanges = list()
iterator: int = 0
while instructionsSplitted[iterator] != "":
    splitted = instructionsSplitted[iterator].split("-")
    idRanges.append([int(splitted[0]), int(splitted[1])])
    iterator += 1
    
idRanges.sort(key=getFirstNum)

ingredientList: list[int] = list()
iterator += 1
while iterator < len(instructionsSplitted):
    ingredientList.append(int(instructionsSplitted[iterator]))
    iterator += 1

ingredientList.sort()

freshIngredients: int = 0

for ingredient in ingredientList:
    for range in idRanges:
        if range[0] > ingredient:
            break
        if range[0] <= ingredient and range[1] >= ingredient:
            freshIngredients += 1
            break

print(str(freshIngredients))