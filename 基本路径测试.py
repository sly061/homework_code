def calculate(x, y):
    if x > 0 and y > 0:
        return x + y
    elif x < 0 or y < 0:
        return x - y
    else:
        return 0

print("CC1:",calculate(2, 3),"TTFF")
print("CC2:",calculate(2, -1),"TFFT")
print("CC3:",calculate(-2, 3),"FTTF")
print("CC4:",calculate(-2, -1),"FFTT")
print("CC4:",calculate(0, 0),"FFFF")