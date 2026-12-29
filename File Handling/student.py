file = open("student.txt", "r")

data = file.readlines()

print(type(data))

file.close()