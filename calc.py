def add(a, b):
    return a + b

def subtract(a, b):
    # Bug: 这里应该是 a - b，但被错误地写成了 a + b
    return a + b

if __name__ == "__main__":
    print("10 - 3 =", subtract(10, 3))
    print("5 + 2 =", add(5, 2))
