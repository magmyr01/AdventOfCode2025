from pathlib import Path
import math

instructions = Path("TextFile.txt").read_text()
pIdRanges = instructions.split(",")

invalidPIds = []


def calculateWindowCount(productId):
    windowCount = []
    x = 1
    pIdLength = len(productId)
    while x <= pIdLength // 2:
        if pIdLength % x == 0:
            windowCount.append(x)
        x += 1
    return windowCount

# foreach range
for currentRange in pIdRanges:
    currentRangeArr = currentRange.split('-')
    currentPIdLength = len(currentRangeArr[0])
    possibleWindows = []
    
    # foreach productId
    for currentPId in range(int(currentRangeArr[0]), int(currentRangeArr[1]) + 1):
        currentPIdStr = str(currentPId)
        
        # if length changed or possibleWindows doesn't contain data, recalculate possible windows
        if currentPIdLength != len(currentPIdStr) or len(possibleWindows) == 0:
            currentPIdLength = len(currentPIdStr)
            possibleWindows = calculateWindowCount(currentPIdStr)
        
        for w in possibleWindows:
            breakLoop = False
            
            for refI in range(0, w):
                for toCompareI in range(refI + w, currentPIdLength, w):
                    if currentPIdStr[refI] != currentPIdStr[toCompareI]:
                        breakLoop = True
                        break
                if breakLoop == True:
                    break
                
            if breakLoop != True:
                invalidPIds.append(currentPId)
                break
            
print(str(sum(invalidPIds)))