a = input().split()
b = int(input())
dic = {}

for i in range(len(a)):
  try:
    a[i] = int(a[i])
    dic[a[i-1]] += a[i]
  except:
    dic[a[i]] = 0
for key in list(dic):
  if dic[key] <= b:
    dic.pop(key)

print(dic)
  