# String32

# S1 va S2 satrlari berilgan. S2 satrining S1 satrida takrorlanishlar sonini chiqaruvchi programma tuzilsin.

s1 = input()
s2 = input()

count = 0
pos = 0

while True:
    pos = s1.find(s2, pos)
    if pos == -1:
        break
    count += 1
    pos += 1

print(count)
