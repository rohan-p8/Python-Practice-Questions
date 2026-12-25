import json

student = {
    "name" : "Rohan",
    "age" : 23,
    "course" : "Python",
}
# print(type(student))

json_str = json.dumps(student)
print("JSON string: ",json_str)
print("Type: ",type(json_str))

student_dict = json.loads(json_str)
print("Student Dict: ", student_dict)
print("Type: ", type(student_dict))