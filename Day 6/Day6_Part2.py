import operator
from pathlib import Path
import re

# Read puzzle input
instructions: str = Path("TextFile.txt").read_text()
instructionsSplitted: list[str] = instructions.split("\n")

def performOperation(operands: list[str], op) -> int:
    result = int(operands[0])
    if len(operands) > 1:
        result = op(int(operands[0]), int(operands[1]))
        
        for index in range(2, len(operands)):
            result = op(result, int(operands[index]))
    
    return result

# foreach column, concatenate the existing numbers
# as long as there are characters in the column
# otherwise, execute the operation
total: int = 0
subTotal: list[str] = list()
for col in range(len(instructionsSplitted[0]) - 1, -1, -1):
    current: list[str] = list()
    for row in range(0, 5):
        if row == 4 and len(current) != 0:
            subTotal.append(''.join(current))
        if row == 4 and instructionsSplitted[row][col] != " ":
            if instructionsSplitted[row][col] == "+":
                total += performOperation(subTotal, operator.add)
            elif instructionsSplitted[row][col] == "*":
                total += performOperation(subTotal, operator.mul)
            subTotal = list()
        elif instructionsSplitted[row][col] != " ":
            current.append(instructionsSplitted[row][col])
    
print(total)            

# numbers: list[list[str]] = list()

# for x in range(0, len(instructionsSplitted) - 1):
#     numbers.append(re.split(" +", instructionsSplitted[x]))
    
# operators = re.split(r"\s+", instructionsSplitted[len(instructionsSplitted) - 1])


# def getOperatorFromStr(op: str):
#     match op:
#         case '+' :
#             return operator.add
#         case '*' :
#             return operator.mul

# def getHighestIndex(iterator: int) -> int:
#     highest: int = 0
#     for x in range(0, 4):
#         if len(numbers[x][iterator]) > highest:
#             highest = len(numbers[x][iterator])
#     return highest

# summa: int = 0
# for x in range(0, len(operators)):
#     op = getOperatorFromStr(operators[x])
#     highestIndex = getHighestIndex(x)
#     summa += performOperation(x, op, highestIndex)
    
# print(str(summa))