firstnumber = float(input("Please enter your first number: "))
print(firstnumber)
operator = input("Please enter your operator (+,-,*,/): ")
print()
secondnumber = float(input("Please enter your second number: "))
print()
if operator == "+":
    result = firstnumber + secondnumber
    print(result)
elif operator == "-":
    result = firstnumber - secondnumber
    print(result)
elif operator == "*":
    result = firstnumber * secondnumber
    print(result)
elif operator == "/":
    if secondnumber != 0:
     result = firstnumber / secondnumber
     print(result)
    else:
        print("Please enter a valid number")
else:
    print("Please enter a valid operator")


