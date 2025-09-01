n, m = map(int, input().split())
matrix = []
for _ in range(n):
    row = input()
    if len(row) < m:
        row = row + " " * (m - len(row))
    matrix.append(row)

decoded = ""
for col in range(m):
    for row in range(n):
        decoded += matrix[row][col]

result = ""
i = 0
while i < len(decoded):
    if decoded[i].isalnum():
        result += decoded[i]
    else:
        if (i > 0 and decoded[i-1].isalnum()) and (i < len(decoded)-1 and decoded[i+1].isalnum()):
            result += " "
        else:
            result += decoded[i]
    i += 1

print(result)