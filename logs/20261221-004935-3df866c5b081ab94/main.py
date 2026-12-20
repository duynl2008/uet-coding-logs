danh_sach = {'A':'','B':'','C':'','D':''}
for i in list(danh_sach):
  danh_sach[i] = input()
# a = sorted(key = danh_sach.valu
# print(a)
b = []
for i in danh_sach.items():
  i = dict(i)
  b += i
print(b[1])
