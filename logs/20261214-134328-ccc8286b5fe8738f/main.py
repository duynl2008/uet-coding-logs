a, b = map(int,input().split())
tong = 0
if a <= 0:
  print(0)
elif a == 1:
  print(1)
else:
  for i in range(a,b+1):
    for k in range(2,i):
      if i%k == 0:
        break
    else:
      tong += i
    continue 
print(tong)
        
      
    
  