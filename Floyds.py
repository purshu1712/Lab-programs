n = 4
d = [[0, 5, 999, 10],
     [999, 0, 3, 999],
     [999, 999, 0, 1],
     [999, 999, 999, 0]]

for k in range(n):
    for i in range(n):
        for j in range(n):
            d[i][j] = min(d[i][j], d[i][k] + d[k][j])

print("Shortest distance matrix:")
for row in d:
    print(row)
