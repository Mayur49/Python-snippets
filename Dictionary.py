#Dictionary -- Key:value pairs
               #key always unique
#mutable and unordered

info = {
    "name" : "mayur",
    "cgpa" : 7.11,
    "subjects" : ["math", "science"]
}

print(type(info))
print(info)


print(info["subjects"])


info["cgpa"] = 8.96

print(info)


print(info.keys())

print(info.values())

print(info.items())

#add new items
info.update({
    "city" : "mumbai"
})

print(info)