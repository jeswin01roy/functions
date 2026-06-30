def add(a,b):
    sum=a+b
    return sum

def multi(c,d):
    multi=c*d
    return multi

def sub(e,f):
    sub= e - f
    return sub

def div(g,h):
    div=g/h
    return div

def main():
    while(True):
        print("\t\t calculator")
        operation= int(input("enter the choice\n1.addition\n2.multiplication\n3.substraction\n4.division \nto terminate enter 5\n"))
        num1= int(input("enter the first number:"))
        num2= int(input("enter the second number:"))
        if(operation==1):
            print(f"the sum of {num1} and {num2} is:",add(num1,num2))
        elif(operation==2):
            print(f"the product of {num1} and {num2} is:",multi(num1,num2))
        elif(operation==3):
            print(f"the difference of {num1} and {num2} is:",sub(num1,num2))
        elif(operation==4):
            print(f"the division value of {num1} and {num2} is:",div(num1,num2))
        elif(operation==5):
            break
        else:
            print("invalid entry:")
main()
    

