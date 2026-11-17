#dictionaries are used to store data in key:value pairs.
#they are mutable ,unordered and don't allow duplicate keys.

info = {
    "key": "value",
    "name" : "sakshi",
    "learning" : "python",
    "age" : 21,
    "is_adult" : True,
    #can also store a list.
    "subjects" : ["python","C","java"],
    #can store a tuple.
    "topics" :("dictionaries","sets")
}

print(type(info))
#to print values:
print(info["name"])
print(info["age"])

#to change the value:
info["name"] = "sakshi"
info["surname"]= "bhakne"
print(info)


#Nested dictionaries:
student = {
    "name" : "sakshi bhakne",
    "subjects" :{
        "phy" : 85,
        "chem" : 82
    }
}
print(student)
print(student["subjects"],["phy"])

#Dictionary Methods:
# .keys()
print(student.keys())
print(list(student.keys()))

