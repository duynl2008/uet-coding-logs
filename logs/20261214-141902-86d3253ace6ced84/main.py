try:
  a = dict(eval(input()))
  tong = 0
  for i in list(a):
    tong += a[i]
  diem_tb = tong/len(a)
  for i in list(a):
    if a[i] < diem_tb:
      a.pop(i)
  x=(diem_tb,a)
  print(x)
 # print(f"({diem_tb}, {sorted(a).replace("'",'"')})")
except:
  print("(0.0, [])")