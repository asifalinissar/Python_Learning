# lambda funciton in python



# used for a short period of time


def double(x):
    return x*2

print(double(5))

lambda x : x * 2
print(double(5))

mul = lambda x , y : x * y
print(mul(4,3))

add = lambda x,y,z : x + y + z
print(add(1,3,5))

full_name = lambda x,y,z : x + y + z
print(full_name("asif",str(5), "nissar"))

check_age = lambda age :True if age > 18 else False

print(check_age(56))