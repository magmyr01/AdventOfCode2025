from pathlib import Path
instructions = Path("TextFile.txt").read_text()
splittedInstructions = instructions.split("\n")

dial = 50
timesatzero = 0

for inst in splittedInstructions:
    direction = inst[:1]
    distance = int(inst[1:])
    if direction == "L":
        while distance > 0:
            dial = dial - 1
            if dial < 0:
                dial = 99
            if dial == 0:
                timesatzero += 1
            distance = distance - 1
    elif direction == "R":
        while distance > 0:
            dial = dial + 1
            if dial > 99:
                dial = 0
                timesatzero += 1
            distance = distance - 1
        
print(str(timesatzero))