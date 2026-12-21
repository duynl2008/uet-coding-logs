n = int(input())
so_uoc = -1
if n <= 3:
  print(0)
else:
  for i in range(2, n):
    if n%i == 0:
      so_uoc += 1
  print(so_uoc)
  