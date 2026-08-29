# # student = {
# #     "name": "John",
# #     "age": 25,
# #     "person" : {
# #         "temperament": "Sanguin",
# #         "religion" : "christianity",
# #         "education" : "PHD",
# #         "family" : {
# #             "father" : "Emeka",
# #             "mother" : "Aisha",
# #         }
# #     }
# # }

# # student2 = (student["person"])
# # print(student2.get("religion"))
# # print(student["person"]["family"]["mother"])


# teacher = {
#     "name": "John",
#     "age": 25,
#     "person" : {
#         "temperament": "Vanilla",
#         "religion" : "islamism",
#         "education" : "PHD",
#         "position" : "Mechanical Engineer",
#         "family" : {
#             "father" : "Emeka",
#             "mother" : "Aisha",
#             "stepsister" : {
#                 "mother" : "Anna"
#             }
#         }
#     }
# }

# teacher2 = (teacher["person"])
# print(teacher2.get("religion"))
# print(teacher["person"]["family"]["mother"])

# for key in teacher:
#     if (key == "person"):
#         print(teacher[key])
# print(sorted(teacher.keys()))

# print(teacher.get("person"))

# print(teacher.pop("age"))

# # print(teacher.clear())

# print(teacher.keys())

# print(teacher.items())

# teacher2 = teacher.copy()
# print(teacher2)

# print(teacher.popitem())
# print(teacher)

# keys = ["name", "age", "person"]
# person = teacher.fromkeys(keys, "10")
# print(person)


# print(teacher.fromkeys(["name", "age", "person"], "unknown"))

# teacher.update({"name": "Paschal", "age": 30, "person": {"temperament": "Chill", "religion": "Christianity", "education": "Masters", "position": "Software Engineer", "family": {"father": "Emmanuel", "mother": "Aisha", "stepsister": {"mother": "Anna"}}}})
# print(teacher)

# teacher.update({"name": "Paschal", "age": 30, })
# print(teacher)

# print(sorted(teacher.items()))
# print(teacher)

# for key, value in teacher.items():
#     print(key, value)

# for key in teacher:
#     print(key, teacher[key])


# # dict1 = {
# #     "a":1
# # }

# # dict2 = {
# #     "b":2
# # }

# # result = dict1 | dict2
# # print(result)



# # DATASET WITH DICTIONARY
# # employees = [
# #     {
# #         "name": "John",
# #         "age": 25,
# #         "salary": 50000,
# #         "id": 1
# #     },
# #     {
# #         "name": "Jane",
# #         "age": 30,
# #         "salary": 60000,
# #         "id": 2
# #     },
# #     {
# #         "name": "Bob",
# #         "age": 35,
# #         "salary": 70000,
# #         "id": 3
# #     },
# #     {
# #         "name": "Alice",
# #         "age": 28,
# #         "salary": 55000,
# #         "id": 4
# #     }
# # ]

# # print(employees[0]["name"])  # Output: John
# # print(employees[1]["salary"])  # Output: 60000
# # print(employees[2]["age"])  # Output: 35
# # print(employees[3]["id"])  # Output: 4

# # employees.reverse() 
# # print(employees)

# # print(employees.__len__())
# # print(max(employees[0].items()))
# # print(min(employees[0].items()))
# # print(type(employees))
# # print(sorted(employees[0].items()))
# # print(employees.copy())
# # print()
# # print(employees.__getitem__(2))
# # print(employees.__contains__({"name": "Bob", "age": 35, "salary": 70000, "id": 3}))

# # for employee in employees:
# #     if employee["age"] >= 18:
# #         print(employee["name"])
        
# # employees[0]["name"] = "Michael"
# # print(employees)
    
# # print(set(employees[0].items()))
# # print(any(employees))
# # print(all(employees))

# # squares = {}
# # for x in range(1, 6):
# #     squares[x] = x ** 2
# # print(squares)

# # squares = {x: x ** 2 for x in range(1, 6)}
# # print(squares)  # Output: {1: 1, 2: 4, 3: 9, 4: 16, 5: 25}

# # # Filtering with if Conditions
# # # You can add an if statement at the end to filter items from the iterable

# # # Only include even numbers
# # even_squares = {x: x ** 2 for x in range(1, 6) if x % 2 == 0}
# # print(even_squares)  # Output: {2: 4, 4: 16}

# # # Only include odd numbers
# # odd_squares = {x: x ** 2 for x in range(1, 6) if x % 2 == 1}
# # print(odd_squares)  # Output: {1: 1, 3: 9, 5: 25}

# # person = {
# #     "name":"Dave"
# # }

# # person.setdefault("age",25)
# # print(person)

# # #If key exists

# # person.setdefault("name","Jude")
# # print(person)

# # school = {
# #     "name" : "University",
# #     "courses" : {
# #         1 : "Mathematics",
# #         2: "English Language",
# #         3: "Economics",
# #         4: "Basic Science"
# #     },
# #     "teacher" : {
# #         "Mathematics" : "Mr. Effiong",
# #         "English Language" : "Mrs Niabari Sandra",
# #         "Economics" : "Mrs Augustina Okoro",
# #         "Basic Science" : "Mrs Victoria"
# #     },
# #     "classes" : {
# #         "Primary 1" : "Sapphire",
# #         "Primary 2" : "Ruby",
# #         "Primary 3" : "Topaz",
# #         "Primary 4" : "DIamond",
# #         "Primary 5" : "Pebbles"
# #     }
# # }



# # print(school)
# # print(school.fromkeys(["name", "courses", "teacher", "classes"], "School Information"))
# # print(len(school))
# # school["name"] = "PASCHAL UNIVERSITY OF WISDOM AND SENSE"
# # print(school)

# # school["teacher"].update(
# #     {
# #         "Chemistry": "Paschal",
# #         "Chancellor" : "Prof. GehGeh"
# #         }
# #     )
# # print(school["teacher"])


teacher ={}

teacher["Person"] = {
    "name": "John",
    "age": 25,
    "person" : {
        "temperament": "Vanilla",
        "religion" : "islamism",
        "education" : "PHD",
        "position" : "Mechanical Engineer",
        "family" : {
            "father" : "Emeka",
            "mother" : "Aisha",
            "stepsister" : {
                "mother" : "Anna"
            }
        }
    }
}
teacher["Student"] = {
    "name": "Jane",
    "age": 20
}

teacher["Course"] = [
    "maths", "physics"
]

print(teacher)
