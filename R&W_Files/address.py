book = {}

book["Mani"] = {
    "name": "Mani",
    "address": 'Gachibowli Hyderabad',
    "phone": 9182296745
}

book["Deep"] = {
    "name": "Deep",
    "address": 'Tenali, vijayawada',
    "phone": 9898989898
}

print(book)
print(type(book))

import json

s = json.dumps(book)
print(s)
print(type(s))

with open("D://data//addressbook.txt","w") as f:
    f.write(s)