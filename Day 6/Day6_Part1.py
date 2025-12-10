import operator
from pathlib import Path
import re

instructions = Path("TextFile.txt").read_text()
instructionsSplitted = instructions.split("\n")

numbers = list()

for x in range(0, len(instructionsSplitted) - 1):
    numbers.append(re.split(" +", instructionsSplitted[x]))

operators = re.split(r"\s+", instructionsSplitted[len(instructionsSplitted) - 1])

def getOperatorFromStr(op: str):
    match op:
        case '+' : 
            return operator.add
        case '*' : 
            return operator.mul

def performOperation(iterator, op):
    result = op(int(numbers[0][x]), int(numbers[1][x]))
    result = op(result, int(numbers[2][x]))
    result = op(result, int(numbers[3][x]))
    return result

sum: int = 0
for x in range(0, len(operators)):
    op = getOperatorFromStr(operators[x])
    sum += performOperation(x, op)
    
print(str(sum))