a = dict(eval(input()))
tong = 0
for i in list(a):
  tong += a[i]
diem_tb = tong/len(a)
print(diem_tb)