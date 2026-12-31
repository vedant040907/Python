# String methods

s1="I am studing python"
print(s1)

print(s1.upper())
print(s1.lower())
print(s1.capitalize())

print(s1.find("am"))

print(s1.count("n"))

print(s1.index("python"))

print(s1.startswith("i"))

print(s1.endswith("n"))

print(len(s1))

print(s1.strip("python"))
print(s1.lstrip("python"))
print(s1.rstrip("python"))

s2="i am learning python "

print(s2.replace("python","java"))

s3="red,yellow,green"
ans=s3.split(",")
print(ans)

s4=["red", "yellow", "green"]
print(" ",joins(s4))