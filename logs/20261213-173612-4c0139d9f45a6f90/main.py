n = int(input())
dic = {}

for i in range(n):
  couse, score = input().split()
  score = int(score)
  if couse not in dic:
    dic[couse] = 0
    dic[couse] += score
  else:
    dic[couse] += score

for i in list(dic):
  print(i, dic[i])