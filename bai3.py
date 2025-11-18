inputNumber = int(input("Nhập vào một số nguyên: "))
if inputNumber % 3 == 0:
    print("Số đó chia hết cho 3")
else:
    print("Số đó không chia hết cho 3")
if inputNumber % 5 == 0:
    print("Số đó chia hết cho 5")
else:
    print("Số đó không chia hết cho 5")
if inputNumber % 3 == 0 and inputNumber % 5 == 0:
    print("Số đó chia hết cho cả 3 và 5")
else:
    print("Số đó không chia hết cho cả 3 và 5")