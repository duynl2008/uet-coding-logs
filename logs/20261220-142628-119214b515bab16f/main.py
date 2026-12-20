N, M = map(int,input().split())
a = list(map(int,input().split()))
b = N - M + 1
while len(a) != b:
  c = max(a)
  a.remove(c)

print(*a)
  