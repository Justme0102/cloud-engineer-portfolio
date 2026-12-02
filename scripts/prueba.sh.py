
try:
    num = int(input("enter a number wethew 1 - 10: "))

    while num < 1 or num > 10:
        print ("this number is not valid")
        num = int(input("enter a number wethew 1 - 10: "))

except ValueError:
    print ("just enter numbers plis")

except NameError:
    print ("you can't enter latters")

    print (f"your number is {num}")
