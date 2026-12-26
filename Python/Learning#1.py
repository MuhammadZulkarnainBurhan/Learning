import random
class ANSI():
    def color_text(code): 
        return "\33[{code}m".format(code=code)

map1 = [[0,0,0],
       [0,0,0],
       [0,0,0]]
def createRandomMap(rows, columns):
    result = []
    for row in range(0, rows, 1):
        newRow = []
        for column in range(0,columns,1):
            newColumn = random.randrange(0,8,1)
            newRow.append(newColumn)
        result.append(newRow)
    return result


rows = 30
columns = 30


rows = int(input('Rows: '))
columns = int(input('Columns: '))

map2 = createRandomMap(rows,columns)
def toLetter(map):
    for row in map:
        for tile in row:
            if tile in [0,1]: print(f"{ANSI.color_text(34)}= ",end="")
            elif tile == 7: print(f"{ANSI.color_text(96)}| ",end="")
            elif tile in [2,3,4]: print(f"{ANSI.color_text(92)}O " , end="")
            elif tile in [5,6]: print(f"{ANSI.color_text(32)}X ", end="")
        print('')

toLetter(map2)
