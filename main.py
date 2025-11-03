import cs50
num = cs50.get_int("Height: ")
while num < 1 or num > 8:
    num = cs50.get_int("Height: ")

for j in range(num):

    for l in range(num-1-j):
        print(" ", end='')
    for i in range(j+1):
        print("#", end='')

    print()
