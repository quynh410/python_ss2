cources = ["HTML", "CSS", "JV"]
companyName = "Rikkei Education"
for element in cources:
    print("Element:", element)
for element in companyName:
    print(f"{element}", end="")

print("")

for element in range(1, 6):
    print(f"{element}", end="")

for element in range(1, 6, 2):
    print(f"{element}", end="")

print("")
# Duyet nguoc mang

for element in range(len(cources)-1, -1, -1):
    print(cources[element], end="")


#  vong lap while
count = 0
while count <= 10:
    count += 1
    if count == 5:
        pass
    print(count)
