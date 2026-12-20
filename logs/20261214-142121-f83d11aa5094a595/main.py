try:
  a = dict(eval(input()))
  tong = 0
  for i in list(a):
    tong += a[i]
  diem_tb = tong/len(a)
  for i in list(a):
    if a[i] < diem_tb:
      a.pop(i)
  b=[]
  for k in a.keys():
    b.append(k)
  
  x=(diem_tb,sorted(b))
  print(str(x).replace("'",'"'))
 # print(f"({diem_tb}, {sorted(a).replace("'",'"')})")
except:
  print("(0.0, [])")