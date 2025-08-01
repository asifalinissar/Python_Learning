# the funciton can accept different number

# if normal function we can only are the number of parameter only give so we used the args

def add(*args):
    sum = 0
    for i in args:
        sum += i
    return sum
print(add(3,51,35,53,32))

# how to change some particular index valiue we can use the list for that

def add1(*stuff):
    sum1 = 0
    stuff = list(stuff)# conver to the list 
    stuff[0] = 0 # changing the value using the index
    for i in stuff:
        sum1 += i
    return sum1
print(add1(3,51,35,53,32))


#d kargs in python
#paramter that will pack all arguments into a dictionary useful so that

# def hello(first, last):
#     print("Hello" + first + last )
# hello(last="ask" , middle = "ajdd|" , last = "slakj")
    
