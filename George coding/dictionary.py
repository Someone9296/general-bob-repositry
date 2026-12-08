sample_dict = {"name": "George","age": "12","city": "London",}
print(sample_dict["name"])

sample_dict["proffession"] = "Student"
print(sample_dict)

del(sample_dict["age"])
print(sample_dict)

sample_dict["city"] = "China"
print(sample_dict)

sample_dict["gender"] = "male"
print(sample_dict)

sample_dict["marks"] = [99,66,87,98]
print(sample_dict["marks"][1])

classroom = {
    "bob": {
        "age": 25,
        "marks": [55, 66, 39, 99, 79]
    },
    "dav": {
        "age": 11,
        "marks": [5, 55, 39, 93, 33]
    }
}

print(classroom)

for i in classroom.keys():
    print(classroom[i])

classroom["dav"]["age"] = 15

print(classroom)