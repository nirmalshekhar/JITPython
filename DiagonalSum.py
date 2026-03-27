n = int(input("Enter matrix size: "))
matrix = []
for i in range(n):
    row = list(map(int, input(f"Row {i + 1}: ").split()))
    matrix.append(row)

primary = 0
secondary = 0
for i in range(n):
    primary += matrix[i][i]
    secondary += matrix[i][n - 1 - i]

combined = primary + secondary
if n % 2 == 1:
    combined -= matrix[n // 2][n // 2]

print(f"Primary diagonal sum: {primary}")
print(f"Secondary diagonal sum: {secondary}")
print(f"Combined diagonal sum: {combined}")
