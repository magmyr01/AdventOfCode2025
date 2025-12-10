from pathlib import Path

instructions = Path("TextFile.txt").read_text()
banks: list[str] = instructions.split("\n")

totalJoltage = 0

for bank in banks:
    #print("Bank: " + bank)
    highest: list[int] = [-1, -1]
    #print("Highest number: " + bank[highest[0]] + bank[highest[1]] + ". Highest indexes: " + str(highest[0]) + str(highest[1]))
    
    for x in range(0, len(bank) - 1):
        y = len(bank) - 1
        while y > x:
            #print("Comparing with: " + bank[highest[0]] + bank[highest[1]] + ". Indexes: " + str(x) + "," + str(y))
            if highest[0] == -1 and highest[1] == -1 or int(bank[x] + bank[y]) > int(bank[highest[0]] + bank[highest[1]]):
                highest[0] = x
                highest[1] = y
                #print("Highest updated. Number: " + bank[highest[0]] + bank[highest[1]] + ". Indexes: " + str(x) + "," + str(y))
            y -= 1
    
    totalJoltage += int(bank[highest[0]] + bank[highest[1]])
    
print(totalJoltage)