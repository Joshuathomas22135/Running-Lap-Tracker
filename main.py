""" Write a python program to build a Running Lap Tracker using Python. They will solve one running points problem in three different ways: using a formula,
using a loop, and using a nested loop. Students will write simple pseudocode, compare time complexity and space complexity, count the number of steps,
and identify which algorithm is most efficient."""

n = 8

# Solution 1 (Formula)

# Algorithm
# Use the formula: n*(n + 1)/2 to calculate total points directly

# Pseudocode
# START
#   totalPoints = n*(n + 1)/2
#   PRINT totalPoints
# END

print("Solution 1 (Formula)")

formulaTotal = n * (n + 1) // 2


print(f"Total Points: {formulaTotal}")
print("Time Complexity: O(1)")
print("Space Complexity: O(1)")
print("\n")

# Solution 2 (Loop)

# Algorithm
# Start the total points from 0
# Add lap numbers one by one

# Pseudocode
# START
#   totalPoints = 0
#   FOR lap FROM 1 TO n:
#       totalPoints = totalPoint + lap
#   PRINT totalPoints
# END

loopTotal = 0
stepsLoop = 0

for lap in range(n, n + 1):
    loopTotal = loopTotal + lap
    stepsLoop = stepsLoop + 1

print("Solution 2 (Loop)")
print(f"Total Points: {loopTotal}")
print(f"Steps Taken: {stepsLoop}")

print("Time Complexity: 0(n)")
print("Space Complexity: 0(1)")
print("\n")

# Solution 3 (Nested Loops)
# Algorithm
# For each lap, count points one by one using another loop

# Pseudocode
# START
# total = 0
# FOR lap FROM 1 TO n
#   total = total + 1
# PRINT total
# END

nestedTotal = 0
stepsNested = 0

for lap in range(1, n + 1):
    for point in range(1, lap + 1):
        nestedTotal = nestedTotal + 1
        stepsNested = stepsNested + 1

print(f"Total Points: {nestedTotal}")
print(f"Steps Taken: {stepsNested}")
print("Time Complexity: 0(n^2)")
print("Space Complexity: 0(1)")
print("\n")