n = int(input())
ben = input().strip()
tong = 13*n//12
if ben == 'R':
  k = n//2
  so_nha = ((tong - 0)//26 + k)*2
elif ben == 'L' and n >= 13:
  k = (n+1)//2
  so_nha = ((tong - 13)//26 + 1 + k)*2-1
elif ben == 'L' and n < 13:
  so_nha = ((n+1)//2)*2-1

print(so_nha)

# n = int(input())
# side = input().strip()

# if side =='L':
#   k = (n+1)//2
#   num = 1
# else:
#   k = n//2
#   num = 2

# count = 0
# while True:
#   if num%13 != 0:
#     count += 1
#     if count == k:
#       print(num)
#       break
#   num += 2