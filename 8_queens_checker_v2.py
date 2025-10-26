# table = [
#   [True, False, False, False, False, False, False, False], 
#   [False, False, False, False, False, False, False, False], 
#   [False, False, True, False, False, False, False, False], 
#   [False, True, False, False, False, True, False, False], 
#   [False, False, False, False, False, False, False, False], 
#   [False, False, False, False, True, False, False, False], 
#   [False, False, False, False, False, False, False, True], 
#   [False, False, False, False, False, False, True, False]
# ]

table = [
  [True, False, False, False, False, False, False, False], 
  [False, False, False, False, False, False, True, False], 
  [False, False, False, False, True, False, False, False], 
  [False, False, False, False, False, False, False, True], 
  [False, True, False, False, False, False, False, False], 
  [False, False, False, True, False, False, False, False], 
  [False, False, False, False, False, True, False, False], 
  [False, False, True, False, False, False, False, False]
]

def determine(table):
  coordinates_x = []
  coordinates_y = []
  for i in range (8):
    for j in range (8):
      if table[i][j] == True:
        if coordinates_x.count(i) > 0:
          return False
        if coordinates_y.count(j) > 0:  
          return False
        coordinates_x.append(i)
        coordinates_y.append(j)

  for i in range (len(coordinates_x)):
    for j in range (len(coordinates_x)):
      if i == j: continue
      if abs(coordinates_x[i] - coordinates_x[j]) == abs(coordinates_y[i] - coordinates_y[j]):
        return False
  
  return True

print(determine(table))