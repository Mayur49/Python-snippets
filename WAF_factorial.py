'''
fact =1
n= int(input("Enter any number"))
for i in range(1, n+1):
    fact = fact * i
print(fact)
'''

def calc_fact(n):
    fact =1
    for i in range(fact, n+1):
        fact = fact * i
    return fact
n = int(input("enter no :"))
print(calc_fact(n))