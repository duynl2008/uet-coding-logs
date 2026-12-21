n = int(input())
so_nguyen_to = []
cac_uoc = []
uoc_nguyen_to = []

if n <= 3:
  cac_uoc = []
else:
  for i in range(2, n):
    if n%i == 0:
      cac_uoc.append(i)

# for i in cac_uoc:
#   for k in range(2, i):
#     if i%k == 0:
#       break
#   else:
#     so_nguyen_to.append(i)
for i in range(2, n):
  for k in range(2, i):
    if i%k == 0:
      continue 
  else:
    so_nguyen_to.append(i)

for i in cac_uoc:
  if i in so_nguyen_to:
    uoc_nguyen_to.append(i)

print(max(uoc_nguyen_to))

# print(max(so_nguyen_to))
  
      
    