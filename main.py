def swap1(a,b):
    a = a ^ a
    a = b ^ a
    a = a ^ b
    print("After swaping a = ", a ,"b = ",b)


def swap2(a,b):
    a = (a & b) + (a | b)
    b = a + (~b) + 1
    a = a + (~b) + 1
    print("After swaping a = ", a ,"b = ",b)

swap1(1,2)
swap2(1,2)