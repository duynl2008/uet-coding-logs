n = int(input())
D = {}

for i in range(n):
  key, value = input().split()
  value = int(value)
  if key not in D:
    D[key] = value
  else:
    D[key] += value

k = int(input())

for j in list(D):
  if D[j] <= k:
    D.pop(j)

R = D
if R == {}:
  print("EMPTY")
else:
  for l in sorted(R):
    print(l, R[l])