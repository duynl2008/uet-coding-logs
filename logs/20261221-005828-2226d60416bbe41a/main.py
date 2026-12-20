danh_sach = {'A':'','B':'','C':'','D':''}
for i in list(danh_sach):
  danh_sach[i] = input()
# a = sorted(key = danh_sach.valu
# print(a)
b = []
for i in danh_sach.items():
  b.append(i)
b.sort(key = lambda x: x[1])
c = []
for i in b:
  c += i[0]
print(*c)
