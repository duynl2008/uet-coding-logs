n = int(input())
ben = input()
so_nha = 13*n//12

if ben == 'R' and so_nha%2 == 0:
  so_nha = so_nha
elif ben == 'R' and so_nha%2 !=0:
  so_nha -= 1
elif ben == 'L' and so_nha%2 == 0:
  so_nha -= 1
elif ben == 'L' and so_nha%2 != 1:
  so_nha = so_nha

if so_nha%13 == 0:
  so_nha -= 2

print(so_nha)


  







