n = int(input())
ben = input()
so_nha = n + n//13
if n%13 != 0:
  if ben == 'R':
    if so_nha%2 == 0:
      print(so_nha)
    else:
      print(so_nha-1)
  else:
    if so_nha == 0:
      print(so_nha-1)
    else:
      print(so_nha)
else:
  if ben == 'R':
    if so_nha%2 == 0:
      print(so_nha)
    else:
      print(so_nha-2)
  else:
    if so_nha == 0:
      print(so_nha-1)
    else:
      print(so_nha)
  









#còn trường hợp n = 13 thì tổng 14 căn căn cuối bên L là 11
