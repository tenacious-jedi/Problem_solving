#reverse Integer

def  reverseInteger(num):
    sign = -1 if num < 0 else 1
    num = abs(num)
    digits = [int(d) for d in str(num)]
    right = len(digits) - 1

    for left in range(len(digits) // 2):
        digits[left], digits[right] = digits[right], digits[left]
        right -= 1

    res = int("".join(map(str, digits))) * sign
    if res < -2**31 or res > 2**31 - 1:
        return 0
    return res

