import random

map1 = [[0,0,0],
       [0,0,0],
       [0,0,0]]
def createRandomMap(rows, columns):
    result = []
    for row in range(0, rows, 1):
        newRow = []
        for column in range(0,columns,1):
            newColumn = random.randrange(0,3,1)
            newRow.append(newColumn)
        result.append(newRow)
    return result
map2 = createRandomMap(3,3)
def toLetter(map):
    for row in map:
        for tile in row:
            if tile == 0: print('% ',end="")
            elif tile == 1: print('X ',end="")
            elif tile == 2: print('O ' , end="")
        print('')


toLetter(map2)
