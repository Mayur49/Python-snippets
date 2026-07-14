#Fuction -- Block of statement that perform a specific task
           # Resuable component of code

'''
def hello(): # function definition
    print("Hello Mayur")
    print("Welcome to python course")

hello() #function call
'''


'''
#2
def sum(a,b): # a, b -- variables
    s= a+b
    return s

#function call
ans = sum(2,3)
print(ans)
ans = sum(3,3)
print(ans)
'''

#calculate avg
'''1
def cal(a,b,c):
    s=(a+b+c)/3
    #avg=s/2
    return s

ans = cal(3,3,3)
print(ans)
'''

def calc(a,b,c):
    sum = a+b+c
    return sum/3
ans = calc(10,15,20)
print(ans)


def sum(a, b=2):
    return a+b
print(sum(5,4))