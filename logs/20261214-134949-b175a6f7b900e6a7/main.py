a = 0 #tương ứng f(n-1)
b = 1 #tương ứng f(n)
c = 1 #tương ứng f(n+1)
n = int(input())
if n == 0:
  c = 0
else:
  for i in range(n-1):
    c = b + a
    a = b
    b = c

print(c)