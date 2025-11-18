def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True


inputNumberA = int(input("Nhập vào số a: "))
inputNumberB = int(input("Nhập vào số b: "))

print(f"Các số nguyên tố từ {inputNumberA} đến {inputNumberB} là:")
for i in range(inputNumberA, inputNumberB + 1):
    if is_prime(i):
        print(i)
