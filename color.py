clist1 = set()
clist2 = set()

n1 = int(input("Enter the number of colors in List: "))
print("Enter the colors to LIST:")

for x in range(n1):
    color = input()
    clist1.add(color)

n2 = int(input("Enter the number of colors in List2: "))
print("Enter the colors to LIST2:")

for x in range(n2):
    color = input()
    clist2.add(color)

diff = clist1.difference(clist2)

print("COLORS IN LIST NOT IN LIST2:", diff)
