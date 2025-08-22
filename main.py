
def sum_n(n):
    return n * (n + 1) // 2   


def arraysum(a):
    total = 0
    for i in a:
        total += i
    return total


a = [12, 3, 4, 15]

print("Sum of first 5 natural numbers:", sum_n(5))
print("Sum of array elements:", arraysum(a))
