rows = int(input("Enter rows: "))
cols = int(input("Enter cols: "))
matrix = []
for i in range(rows):
    row = list(map(int, input(f"Row {i + 1}: ").split()))
    matrix.append(row)
result = [[matrix[i][j] for i in range(rows)] for j in range(cols)]
print("Transposed (Pythonic):")
for row in result:
    print(row)