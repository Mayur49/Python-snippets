'''
f= open("sample.txt", "r")

# data = f.read()

# print(data)
# print(type(data))

'''
# data=f.readline()
# print(data)

# data=f.readline()
# print(data)
'''

# data=f.readlines()
# print(data)

f.close()
'''
'''
f = open("sample.txt", "w")

f.write("this data is overwriten now \n mayur zolekar")
'''
'''
f = open("sample.txt", "x")

print(f.truncate("I have added some contenct at the end"))
'''
'''
f = open("sample2.txt", "x")

f.write("this is the new file \n we can create without adding file")
'''
'''
f = open("sample2.txt", "a+")
f.write("\t hi anmay \n hi zolekar family  ")

f.close()
'''
data=True
line = 1
word = "sonal"
with open("sample.txt", "r") as f:
    while data:
        data = f.readline()
        if(word in data):
            print(f"{word} found at line no {line}")
            break
        print(data)
        line += 1