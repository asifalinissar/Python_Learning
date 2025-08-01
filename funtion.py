# learning how the functions 
# funciton is used for repeating a particular code for a long time

def hello(name , lastName):
    print('hello' + name + lastName)
    print("have a nice day")
    
hello("asif" , "ali")


# explain the return statement in pyton

def mul(num1, num2):
    result = num1 * num2
    return result

result = mul(32,10)
print(result)

# anothe way to reduse the number of line of code

def multi(number1, number2):
    return number1*number2
print(multi(23,10))

# nested funtions call
num = input("enter a whole positive number;")
num = float(num)
num = abs(num)
num = round(num)
print(num)


round(abs(float(input("enter whole number"))))


# learning the local and global verison of the name