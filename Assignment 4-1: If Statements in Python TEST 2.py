charge = 0.00
numChars = 20
color = "gold"
woodType = "pine"

charge = 35.00

if numChars > 5:
    charge += (numChars - 5) * 4

if woodType == "oak":
    charge += 20.00

if color == "gold":
    charge += 15.00

print(f"The charge for this sign is ${charge:.2f}")

