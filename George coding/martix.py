#
'''
matrix = [[1,2,3],
          [4,5,6],
          [7,8,9]
          ]

print(len(matrix))
print(len(matrix[0]))
print(matrix[1][2])
print(matrix[2][1])

for i in range(len(matrix)):
    for j in range(len(matrix[0])):
        print(matrix[i][j],end=" ")
    print()


row = int(input("Enter the number rows: "))
columns = int(input("Enter the number of columns: "))

matrix = []

for i in range(row):
    temp = []

    for j in range(columns):
        x = int(input("Enter an element: "))
        temp.append(x)

    matrix.append(temp)
print(matrix)

'''
'''
matrix = [[1,2,3],
          [4,5,6],
          [7,8,9]
          ]
for i in range(3):
    print(matrix[i][2-i])

matrix = [[1,2,3],
          [4,5,6],
          [7,8,9]
          ]
for i in range(3):
    print(matrix[i][i])

'''

matrixA = [[1,2],[3,4]]
matrixB = [[5,6],[7,8]]

result = [[0,0],[0,0]]

for i in range(2):
    for j in range(2):
        for k in range(2):
            result[i][j] += matrixA[i][k] * matrixB[k][j]
print(result)

#result[0][0] = (1x5)+(2x7) = 19





















'''row = input("Enter row: ")

column = input("Enter column: ")


user_input = input("Enter an row: ")

num = int(user_input)

print("You entered: {row}")


user_input = input("Enter an column: ")

num = int(user_input)

print("You entered: {column}")'''