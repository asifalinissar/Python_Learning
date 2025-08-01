import os

path = "C:\\Users\\Admin\\Desktop\\test.txt"

if os.path.exists(path):
    print("that location exists : ")
    if os.path.isfile(path):
        print("that is a file")
elif os.path.isdir(path):
    print("that is a directory")
else: 
    print("that location doen't exisits")

# reading a file in  using python
# write a file

text = "hai hello"
with open('C:\\Users\\Admin\\Desktop\\test.txt','a') as file:
    file.write(text)

