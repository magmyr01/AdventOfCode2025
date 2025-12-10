from pathlib import Path

# Needed to check how to solve this one. Didn't copy the answer, just how to solve it then implemented it myself

instructions = Path("TextFile.txt").read_text()
banks: list[str] = instructions.split("\n")    

totalJoltage = 0

for bank in banks:
    bankLength: int = 100
    batteryCount: int = 12
    indexes: str = ""
    highestIndex = -1
    startIndex: int = 0
    
    while len(indexes) < batteryCount:
        print("-----------------------------")
        print("From " + str(startIndex) + " to " + str(bankLength - (batteryCount - len(indexes) - 1)))
        for x in range(startIndex, bankLength - (batteryCount - len(indexes) - 1)):
            if x == 93:
                print()
            if highestIndex < 0 or bank[x] > bank[highestIndex]:
                highestIndex = x
        
        print("Highest in window: " + str(bank[highestIndex]) + " at index: " + str(highestIndex))
        indexes += str(bank[highestIndex])
        startIndex = highestIndex + 1
        highestIndex = -1
        print("New start index: " + str(startIndex))
    
    totalJoltage += int(indexes)
    
print(totalJoltage)