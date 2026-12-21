a = list(input().split())

for i in range(len(a)-1):
  for k in range(i+1 ,len(a)):
    if len(a[i]) > len(a[k]):
      a[i], a[k] = a[k] , a[i]
print(*a)
    
    