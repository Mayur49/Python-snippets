#tuple -- immutable sequence of values

''''
tup = (1,2,3,4,6,7,8,"mayur")

print(tup)
print(type(tup))
print(len(tup))

#tup=(5) # behave like a expression  
'''
#slicing
#print(tup[4:8])


'''
tups=(1,2,3,4,5,4,5)
sum=0

for val in tups:
    sum += val
    print(sum)
print("working fine")


print(tups.index(4))
print(tups.count(5)) #count total occurance

'''

