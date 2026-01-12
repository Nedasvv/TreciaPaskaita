#-----1-----
print("-----1-----")

for i in range (10):
    print("Labas")

#-----2-----
print("-----2-----")

x = 0
while x < 10:
    print(x)
    x += 1

#-----3-----
print("-----3-----")

masyvas = ["a1", "a2", "a3", "a4", "a5", "a6", "a7", "a8", "a9", "a10", ]

#-----4-----
print("-----4-----")

for i in masyvas:
    print(i)

#-----5-----
print("-----5-----")

for i in range(len(masyvas)-1, -1, -1):
    print(masyvas[i])

#-----6-----
print("-----6-----")

for i in range(10, 51, 2):
    print(i)

#-----7-----
print("-----7-----")

for i in range(10, 51, 2):
    if i % 10 == 0:
        continue
    print(i)

#-----8-----
print("-----8-----")

kiek = 0

for i in range(21):
    if i % 2 == 0:
        kiek += 1

print(kiek)

#-----9-----
print("-----9-----")
