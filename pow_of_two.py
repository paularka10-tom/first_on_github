
def is_pow_two(x):
    if x <= 0:
        return False
    elif x==1:
        return True
    elif x % 2 != 0:
        return False
    return is_pow_two(x//2)

a = int(input("Enter your number: "))
print("result: ",is_pow_two(a))