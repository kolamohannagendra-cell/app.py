person = {
    "name": "mohan",
    "age": 22,
    "hobbies": "riding",
    "studies": "b.tech",
}

person["name"] = "kola"
person["age"] = 24
person["phone"] = 9999999

person.update({"name": "nagendra"})
person.update({"weight": "77" , "phone": 888888})

person.pop("phone")
del person["age"]
person.clear()


print(person)