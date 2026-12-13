ten =input()
sinh_nhat = input()
nam_nay = int(input())

ngay, thang, nam = sinh_nhat.split("-")
tuoi  = nam_nay - int(nam)
dic = {"name": ten, "age": tuoi}
if tuoi < 0:
  print(f"Calculated age is negative ({tuoi})!")
else:
  print(dic)