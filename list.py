#list - mutable sequence of values

marks =[12,13,14,16,18,19]

print(marks)
print(marks[2])
print(len(marks))

marks[2] = 23
print(marks[2])
print(marks)


marks[2] = "mayur"
print(marks)

#slicing
print(marks[2:4])
print(marks[4:])

#Methods
'''
nums= [12,1,2,8,3]

nums.append(4)
print(nums)

nums.insert(2,5)
print(nums)

nums.sort()
print(nums)

nums.reverse()
print(nums)
'''

#Using loops with list
'''
num=[1,2,5,4,6,9,8]

for i in num:
    print(i)
    num.sort()

print(num)
'''
nums= [12,1,2,8,3]

x=8
idx=0

for val in nums:
    if(val == x):
        print(f"{x} found at {idx}")
        break
    idx += 1


