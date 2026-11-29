# Bài 6.1
s = input().lower()
ds_tu = s.split()
d = {}
for tu in ds_tu:
    if tu in d:
        d[tu] += 1
    else:
        d[tu] = 1
print(d)

# Bài 6.2
list1 = input().split()
list2 = input().split()
d = {}
for i in range(len(list1)):
    d[list1[i]] = int(list2[i])
print(d)

# Bài 6.3
d = {}
while True:
    s = input()
    if s == "":
        break
    ten, sl = s.split()
    d[ten] = int(sl)
# Câu a
print(d)

# Câu b
kq = []
for ten in d:
    if d[ten] >= 200:
        kq.append(ten)
print(", ".join(kq))

# Câu c
tong = 0
for ten in d:
    tong += d[ten]
print(tong)

# Câu d
ds_xoa = []
for ten in d:
    if d[ten] <= 100:
        ds_xoa.append(ten)
for ten in ds_xoa:
    del d[ten]
print(d)

# Câu e
ten_can_tim = input()
if ten_can_tim in d:
    d[ten_can_tim] += 100
print(d)

# Bài 6.4
n = int(input())
S = []
M = []
for i in range(n):
    S.append(input())
for i in range(n):
    M.append(int(input()))

D = {}
for i in range(n):
    D[S[i]] = M[i]

# Câu a
print(S)
print(M)
print(D)

# Câu b
ds = sorted(D.items(), key=lambda x: x[1])
D = dict(ds)
print(D)

# Câu c
st = input()
x = int(input())
if st in D:
    D[st] += x
else:
    D[st] = x
print(D)

# Câu d
tong = 0
for k in D:
    tong += D[k]
print(tong)

# Câu e
ds_xoa = []
for k in D:
    if D[k] >= 150:
        ds_xoa.append(k)
for k in ds_xoa:
    del D[k]
print(D)

# Bài 6.5
sv = {}
stt = 1
while True:
    s = input()
    if s == "":
        break
    parts = s.split()
    tuoi = int(parts[-1])
    ho_ten = " ".join(parts[:-1])
    sv[stt] = {'name': ho_ten, 'age': tuoi}
    stt += 1
print(sv)