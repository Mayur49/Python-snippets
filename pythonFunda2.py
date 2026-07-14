
'''
a=10
b=20

if(a>b):
    print("b is greater than a")
else:
     print("a is greater than b")

'''

'''
age=12

if age >=18:
     print("you can vote")
else:
     print("you can't vote")

'''

'''
color = input("Enter color :")

if color == "red":
     print("stop")
elif color == "go":
     print("go")
elif color == "yellow":
     print("look")
else:
     print("wrong traffic color")

'''     
'''  
colour = "green"

if colour =="red":
     print("wait")
elif colour == "yellow":
     print("look")

elif colour == "green":
     print("go")

'''
'''
age = int(input("Enter Age :"))

if age < 13:
    print("child")
elif (age >=13 and age <=18):
    print("teenages")
elif age >= 18:
    print("gen z")
else:
    print("xxxxxx")
'''
'''
username = input("Enter username :")
password = input("Enter passowrd :")

if (username == "admin" and password == "pass"):
    print("login successfully")
elif (username !="admin"):
    print("username wrong")
else:
    print("password wrong")
'''

'''
n= int(input("Enter Number :"))

if(n % 5 == 0):
    print("Multiple of 5")
else:
    print("Not multiple of 5")

'''

'''
n= int(input("Enter Number :"))

if(n % 2 == 0):
    print("Even")
else:
    print("Odd")
'''


''' Nesting

'''
'''
username = input("Enter username :")
password = input("Enter passowrd :")

if (username == "admin" and password == "pass"):
    print("login successfully")
elif (username !="admin"):
    print("username wrong")
else:
    if (username !="admin"):
        print("username wrong")
    else:
        print("password wrong")
    
'''

''' Case conceptin python


color = input("Enter color :")

match color:
     case "red":
        print("stop")
     case "go":
        print("go")
     case "yellow":
        print("look")
     case _:
        print("wrong color")
'''
#infinite
'''
while True:
    print("Hello World")
    '''
'''
count=0   #iterator 
while(count <=5):
    print("Hello world ", count)
    count +=1

print("After loop ", "count = " , count)
'''


'''

i=1

while(i <=5):
    print(i)
    i += 1

'''
'''reverse
i=5
while(i >=1):
    print(i)
    i -= 1 
    '''

'''Multiplication of 6
i=1
while(i <= 10):
    print(i*6)
    i += 1 
'''
'''
#Multiplication of table ex 12
n= int(input("Enter number :" ))

i=0
while(i < 10):
    print(n * (i+1))
    i += 1 
'''

'''
i=1

while(i <=10):
    if(i % 6 == 0):
        break
    print(i)
    i += 1 #Updation loop its imp when we increment the statement
print("outside loop.....")

'''

'''
i=0

while(i <=10):
    if(i % 6 == 0):
        i +=1
        continue
    print(i)
    i += 1 #Updation loop its imp when we increment the statement
print("outside loop.....")
'''
'''
#odd numbers
i=1

while(i < 10):
    print("odd numbers are : " ,i)
    i +=2
print("outside")
'''
'''
i=0

while(i <= 10):
    i += 1 
    if(i % 2 ==0):    
        continue
    print("odd with continue :" , i)
    i +=1
print("outside")
'''

#Range function range(start, stop, step) or range(start, stop) or range(stop)
''' 
for i in range(5):
    print(i)

for i in range(3, 8, 2):
    print(i)
'''

#Print sum of first n natural number
'''
sum=0

for i in range(1, 5+1):
    sum += i
    print(i)
print("sum = ", sum)
'''


n= int(input("Enter any number"))
sum=0
for i in range(1, n+1):
    sum = sum +i
print("sum =", sum)