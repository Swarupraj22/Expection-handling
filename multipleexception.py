try:
    num1,num2=eval(input("Enter the two numbers,separeted by a comma:"))
    result=num1/ num2
    print("Result is",result)

except ZeroDivisionError:
    print("division by Zero is error!")

except SyntaxError:
    print("Comma is missing.")

except:
    print("Wrong input")

else:
    print("wrong exceptions")

finally:
    print("this will execute")