book = {"title": "Python Basics", "price": 250}
book["price"] = 300                  # update a value
book["author"] = "Ravi"              # add a new key
del book["author"]                   # delete a key

print(book)
print("price" in book)               # check if a key exists
print(book.get("pages", "Not found"))  # default if the key is missing
print(list(book.keys()))             # all keys
print(list(book.values()))           # all values