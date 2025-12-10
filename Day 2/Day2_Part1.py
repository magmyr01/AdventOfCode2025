from pathlib import Path
instructions = Path("TextFile.txt").read_text()
pIdRanges = instructions.split(",")

invalidPIds = []

# foreach range
for currentRange in pIdRanges:
    currentRangeArr = currentRange.split('-')
    currentPIdLength = len(currentRangeArr[0])
    windowSize = 0
    
    # foreach productId
    for currentPId in range(int(currentRangeArr[0]), int(currentRangeArr[1]) + 1):
        currentPIdStr = str(currentPId)
        
        if currentPIdLength != len(currentPIdStr) or windowSize == 0:
            if (len(currentPIdStr) / 2) % 1 != 0:
                continue
            currentPIdLength = len(currentPIdStr)
            windowSize = currentPIdLength // 2
        
        breakLoop = False    
        for refI in range(0, windowSize):
            for toCompareI in range(refI + windowSize, currentPIdLength, windowSize):
                if currentPIdStr[refI] != currentPIdStr[toCompareI]:
                    breakLoop = True
                    break
            if breakLoop == True:
                break
            
        if breakLoop != True:
            invalidPIds.append(currentPId)

print(str(sum(invalidPIds)))