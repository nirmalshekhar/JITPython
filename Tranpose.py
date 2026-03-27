rows = int(input("Enter rows: "))
cols = int(input("Enter cols: "))
matrix = []
for i in range(rows):
    row = list(map(int, input(f"Row {i + 1}: ").split()))
    matrix.append(row)

result = []
for j in range(cols):
    new_row = []
    for i in range(rows):
        new_row.append(matrix[i][j])
    result.append(new_row)

print("Original:")
for row in matrix:
    print(row)

print("Transposed:")
for row in result:
    print(row)


