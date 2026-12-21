n = int(input())
so_uoc = -1
if n <= 3:
  so_uoc = 0
else:
  for i in range(2, n):
    if n%i == 0:
      so_uoc += 1

if n%2 == 0 and so_uoc >= 2:
  print("YES")
else:
  print("NO")