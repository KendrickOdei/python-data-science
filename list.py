myList = ["apple","banana","strawberry"]

newList = [x if x != "banana" else "mango" for x in myList]


print(newList)