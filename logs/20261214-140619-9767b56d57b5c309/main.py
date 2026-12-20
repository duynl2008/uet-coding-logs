try:
  a = dict(eval(input()))
  tong = 0
  for i in list(a):
    tong += a[i]
  diem_tb = tong/len(a)
  for i in list(a):
    if a[i] < diem_tb:
      a.pop(i)
  print(sorted(a))
except:
  print("(0.0, [])")