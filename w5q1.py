def largest():
    a=int(input("enter the first number"))
    b=int(input("enter the second number"))
    c=int(input("enter the third number"))
    if a>b and a>c:
        print("first number is the largest number")
    elif b>a and b>c:
        print("second number is the greatest number")
    else:
       print("third number is the largest number")
largest()

def rec():
    l=int(input("enter the length of the rectangle:\n"))
    b=int(input("enter the breadth of the rectangle:\n"))
    rec=l*b
    print("the area of the rectangle is:\n",rec)
rec()

def cir():
    pi=3.14
    r=int(input("enter the radius of the circle:\n"))
    cir=2*pi*r
    print("the circumference of the circle is:\n",cir)
cir()

def swap():
    a=input("enter the character of a:\n")
    b=input("enter the character of b:\n")
    temp=a
    a=b
    b=temp
    print("the value of a after swapping is:",a)
    print("the value of b after swapping is:\n",b)
swap()

def dist():
    x1=int(input("enter the value of the first coordinate:\n"))
    x2=int(input("enter the value of the second coordinate:\n"))
    dis=x2-x1
    print("the distance between the given coordinates are:\n",dis)
dist()
        
