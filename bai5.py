inputNumber = input("Nhập vào một số nguyên dương n: ")

reverse = ""

for i in range(len(inputNumber) - 1, -1, -1):
    reverse += inputNumber[i]

if inputNumber == reverse:
    print("Số đó là số đối xứng")
else:
    print("Số đó không phải là số đối xứng")
