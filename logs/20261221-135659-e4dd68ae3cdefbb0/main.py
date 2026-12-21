def hamming_distance(x, y):
  bit_x = ''
  bit_y = ''
  tong = 0
  
  while x >0:
    bit_x = str(x%2) + bit_x
    x = x//2
  while y > 0:
    bit_y = str(y%2) + bit_y
    y = y//2

  while len(bit_x) != len(bit_y):
    if len(bit_x) < len(bit_y):
      bit_x = '0' + bit_x
    else:
      bit_y = '0' + bit_y

  for i in range(len(bit_x)):
    if bit_x[i] != bit_y[i]:
      tong += 1
  return tong

x, y = map(int,input().split())
print(hamming_distance(x, y))
    
  
    