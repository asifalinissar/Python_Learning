# execption is used to interput the flow

try :
    numerator = int(input("enter the number"))
    denominator = int(input("enter another number"))
    result = numerator / denominator

except ValueError as e:
    print(e)
    print("enter only the number")

except ZeroDivisionError as e:
    print(e) 
    print(" this value cannot be edited by zero")
except Exception as e:
    print(e)
    print("some error occured")
else :
    print(result)
    
finally:
    print("all the steps compeleted")