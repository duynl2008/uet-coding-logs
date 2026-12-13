a = list(input().split())
dic = {}

for i in a:
  if i not in dic:
    dic[i] = 0
  dic[i] += 1

print(dic)
  