matrix=[[1,2,3],
        [4,5,6],
        [7,8,9]]
total=0
for row in matrix:
    for num in row:
        total+=num
print(total)

for row in matrix:
    print(row)

matrix=[[1,2,3],
        [4,5,6]] 
transpose=[]

for i in range (len(matrix[0])): 
    new_row=[]
    for j in range(len(matrix)):
      new_row.append(matrix[j][i])
    transpose.append(new_row)
print(transpose)

matrix=[[12,18,9],
        [4,15,6],
        [8,3,10]]
max_val=matrix[0][0]
for row in matrix:
    for num in row:
        if num>max_val:
            max_val=num
print(max_val)

matrix=[[1,2,3],
        [4,5,6],
        [7,8,9]]

for i in range(len(matrix)):
    n=len(matrix)
    #print(matrix[i][i])
    print(matrix[i][n-i-1])

