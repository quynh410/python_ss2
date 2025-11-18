inputNumber = int(input("Nhập vào một số nguyên: "))
if inputNumber % 2 == 0:
    print("Số đó là số chẵn")
else:
    print("Số đó là số lẻ")
if inputNumber > 1:
    for i in range(2, inputNumber):
        if inputNumber % i == 0:
            print("Số đó không phải là số nguyên tố")
            break
    else:
        print("Số đó là số nguyên tố")