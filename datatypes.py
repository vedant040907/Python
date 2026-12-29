# indexes

name=("python")
print(name[2])
print(name[3])
print(name[4])
print(name[5])

l1=(1,2,3,4.5,(True,"vedant"))
print(l1[4])
print(l1[2])
print(l1[4][1][3])

dict1={
    "name":"mihir",
    "age":24,
    "qualification":"Btech",
    "married":False,
    "Fruits":["Mango","Pineapple"],
    "Activities":{
        "location":"panvel",
        "hobbies":["Roaming","Dumb Scrolling","Talkative"]}
}

print(dict1)
print(dict1["name"])
print(dict1["Activities"]["location"])
print(dict1["Activities"]["hobbies"][2][4])

# immutable

li1=(1,2,3)
li2=li1
print(li2)
li1=(33,4,5)
print(li1)
print(li2)

#mutable

len1=[1,2,3]
len2=len1
len1[0]=33
print(len1)
print(len2)