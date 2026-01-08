import math
A = float(input("enter A"))
B = float(input("enter B"))
C = float(input("enter C"))
delta = (B ** 2) - (4 * A * C)
if delta > 0:
    k1 = (-B + math.sqrt(delta)) / (2 * A)
    k2 = (-B - math.sqrt(delta)) / (2 * A)
    print(k1, "\n" ,k2)
elif delta == 0:
    k = (-B) / (2 * A)
    print(k)
else:
    print("because delta < 0 :")
    print("has no real roots")