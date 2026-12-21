a = list(input().split())

# for i in range(len(a)-1):
#   for k in range(i+1 ,len(a)):
#     if len(a[i]) > len(a[k]):
#       a[i], a[k] = a[k] , a[i]

# for i in range(len(a)-1):
#   for k in range(i+1 ,len(a)):
#     if len(a[i]) == len(a[k]):
#       x = a[i]
#       y = a[k]
#       if ord(x[0]) > ord(y[0]):
#         a[i], a[k] = a[k], a[i]
#       else:
#         continue 

# print(*a)

print(*sorted(a))

    