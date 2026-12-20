def tam_giac(x,y,z):
  if x+y>z and x+z>y and y+z>x:
    if a == b == c:
      return 'Tam giac deu'
    elif a ==b != c or a == c != b or b == c != a:
      return 'Tam giac can'
    else:
      return 'Tam giac thuong'
  else:
    return 'Khong phai tam giac'

a, b, c = map(int,input().spliyt())
print(tam_giac(a,b,c))