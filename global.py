# this shows how the python deals with the local variable and global variable



name = "asif"

def call():
    name = "ali"
    print(name)
    
call()   
print(name)