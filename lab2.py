#1. Find the number is positive or negative
n=int(input("enter any num: "))
if n>0:
    print("positive")
else:
    print("negative")

#2.Find the number is positive,negative or zero

n=int(input("enter any num: "))
if n>0:
    print("psitive")
elif n==0:
    print("zero")
else:
    print("negative")

#3. Eligibility to vote
n=int(input("enter your age: "))
if n>=18: 
    print("eligible")
else:
    print("not eligible")

#4.)Eligibility to donate blood
n=int(input("enter your age: ")
if n>=18:
      print("you are eligible to donate blood")
else:
    print("you are not eligible")

#5.Leap number
n=int(input("enter the year: "))
if n%400==0:
    print("its a leap year")
elif n%100==0:
    print("its not A leap year")
elif n%4==0:
    print("its a leap year: ")
else :
    print("its not a leap year")

#6.get the total marks and fing the average
m=int(input("maths mark: "))
s=int(input("science mark: "))
sc=int(input("social mark: "))
if m>50 and s>50 and sc>50:
    total=m+s+sc/3
    print(total)

#7. write a program to convert farenheit to centigrade and viceversa  (c=(5/9)f-32)
f=int(input("enter any num: "))
c=(5/9)*(f-32)
print(c)
c=int(input("enter any num: "))
f=(9/5)*(c+32)
print(f)

#8.swap two nos without using third variable
a=22
b=33
a,b=b,a
print(a,b)

#9.find out whether the number is single digit or not
a=int(input("enter any num: "))
if  a>=10:
    print("it is double digit")
else:
    print("it is single digit")

#10.)find the largest of three numbers
a=int(input("enter a: "))
b=int(input("enter b: "))
c=int(input("enter c: "))
if a>b:
    if a>c:
       print("a is greater")
if b>c:
    if b>a:
        print("b is greater")
else:
    print("c is greater")
#11.using if ,elif,else statement , frame a calculator program
a=int(input("enter any num: "))
b=int(input("enter any num: "))
c=input("mathematical operator: ")
if c=="add":
    print(a+b)
elif c=="sub":
    print(a-b)

elif c=="multiply":
    print(a*b)
elif c=="div":
    print(a/b)
else:
    print("error")
#12)check whether the number is single digit or not..if
##    the given number is single digit then display them in words.

n=int(input("enter any number: "))
if n>0 and n<=9:
    print("its a single digit:")
    if n==1:
        print("one")
    elif n==2:
        print("two")
    elif n==3:
        print("three")
    elif n==4:
        print("four")
    elif n==5:
        print("five")

    elif n==6:
        print("six")
    elif n==7:
        print("seven")
    elif n==8:
        print("eight")
    elif n==9:
        print("nine")
   
else:
    print("it is not a single digit")
#13.get the subject marks for a single student program to get total and average and percentage
##if %>=80
#grade 1 % 60 to 80 grade 2 % <60   grade 3
a=int(input("tam: "))
b=int(input("eng: "))
c=int(input("mat: "))
d=int(input("sci: "))
e=int(input("soc: "))
total=a+b+c+d+e
print("total: ",total)
avg=total/5
per=avg*100
print("percentage: ",per)
if per>=80:
    print("grade 1")
elif per>60 and per<80:
    print("grade 2")
elif per<60:
    print("grade 3")
else:
    print("error")
    
#14.14)calculate the energy bill units consumed
    #rate 200-300 3.50
    #100-200
    #<100
    #3.50 2.50 1.50
n=int(input("enter energy bill units: "))
if n>200 and n<=300:
    print(n*3.50)
elif n>=100 and n<=200:
    print(n*2.50)    
elif  n<100:
    print(n*1.50)
else:
    print("enter correct unit value")

#15) get a two digit number: print the digits of number seperately
a=int(input("enter a num: "))
b=a%10
print(b)
c=a//10
print(c)
#16. Get theory score and practical score and check whether it is validProvided:
#theory total=50
#practical total=50
#total score=100

t=int(input("enter theory mark: "))
p=int(input("enter practical mark: "))
total=int(input("enter total:"))
if t==50 and p==50 and total==100:
          print("valid")
else:
    print("invalid")





















