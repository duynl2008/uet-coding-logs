a = list(map(int,input().split()))
hon = 0
kem = 0
for i in range(len(a)-1):
  if a[i] < a[i+1]:
    hon += 1
  elif a[i] > a[i + 1]:
    kem += 1

if hon + 1 == len(a):
  print("Tang")
elif kem + 1 == len(a):
  print("Giam")
else:
  print("Vo danh")
         