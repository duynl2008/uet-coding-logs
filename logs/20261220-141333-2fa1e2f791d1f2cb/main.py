n = int(input())
ben = input()
so_nha = n + (n-1)//12

if ben == 'R' and so_nha%2 != 0:
  so_nha -= 1
elif ben == 'L' and so_nha%2 == 0:
  so_nha -= 1

if so_nha%13 == 0:
  so_nha -= 2

print(so_nha)


  







