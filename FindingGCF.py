NumberSmallest=int(input("Enter samllest Number"))
NumberLargest=int(input("Enter largest Number"))

while (NumberSmallest):
    numberStorage=NumberSmallest
    NumberSmallest=NumberLargest%NumberSmallest
    NumberLargest=numberStorage


print("The number's HCF is",NumberLargest)