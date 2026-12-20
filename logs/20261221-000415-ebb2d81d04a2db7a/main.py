a = eval(input())
b = []
for i in range(len(a)):
  tong = 0
  for k in range(i+1,len(a)):
    if a[i] > a[k]:
      tong += 1
      b.append(tong)

print(b)