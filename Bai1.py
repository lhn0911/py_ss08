a = [1, 2, 3, 4, 5, 6, 7, 8, 9, 9, 9, 9, 9]
# lay vi tri chan
print(a[0::2])

# chuyen thanh tuple
print(tuple(a))

# tao dict
print({i: a[i] for i in range(len(a))})

# So phan tu trung
unique_set = set(a)
print(len(a) - len(unique_set))
