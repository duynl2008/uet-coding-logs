n = int(input())
so_nguyen_to = []
for i in range(2, n):
  for k in range(3, i):
    if i%k == 0:
      break
    else:
      so_nguyen_to.append(i)
print(max(so_nguyen_to))
      
    