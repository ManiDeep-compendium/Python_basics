import json
file = open("D://data//addressbook.txt","r")
s = file.read()
file.close()
print(type(s))

addresses = json.loads(s)
print(addresses["Mani"]["phone"])
for address in addresses:
    print(addresses[address])

