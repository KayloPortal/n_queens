# table = [
#   [False, False, False, False, False, False, False, False], 
#   [False, False, False, False, False, False, False, False], 
#   [False, False, False, False, False, False, False, False], 
#   [False, False, False, False, False, False, False, False], 
#   [False, False, False, False, False, False, False, False], 
#   [False, False, False, False, False, False, False, False], 
#   [False, False, False, False, False, False, False, False], 
#   [False, False, False, False, False, False, False, False]
# ]

# The goal of this file is to determine if a given 8x8 chess table, is correct answer to the problem, or not.

table = [
  [True, False, False, False, False, False, False, False], 
  [False, False, False, False, False, False, False, False], 
  [False, False, True, False, False, False, False, False], 
  [False, True, False, False, False, True, False, False], 
  [False, False, False, False, False, False, False, False], 
  [False, False, False, False, True, False, False, False], 
  [False, False, False, False, False, False, False, True], 
  [False, False, False, False, False, False, True, False]
]

# We know that for the problem to be solved and for the solution to be correct, in each row, column and
# diagonal, there should only be one queen.

# So: we check the row, columns, and diagonals.

is_correct_answer = True

for i in range(8):
  # Checking rows
  if table[i].count(True) != 1:
    is_correct_answer = False
    break
  count = 0
  # Checking columns
  for j in range (8):
    if table[j][i] == True:
      count += 1
  if count != 1:
    is_correct_answer = False  
    break
  # Checking Digonals
  