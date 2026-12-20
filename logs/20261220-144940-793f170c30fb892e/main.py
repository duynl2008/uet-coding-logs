# n = int(input())
# ben = input()
# so_nha = n + (n-1)//12

# if ben == 'R' and so_nha%2 != 0:
#   so_nha -= 1
# elif ben == 'L' and so_nha%2 == 0:
#   so_nha -= 1

# if so_nha%13 == 0:
#   so_nha -= 2

# print(so_nha)

n = int(input())
side = input().strip()

if side =='L':
  k = (n+1)//2
  num = 1
else:
  k = n//2
  num = 2

count = 0
while True:
  if num%13 != 0:
    count += 1
    if count == k:
      print(num)
      break
  num += 2
  
  


  







