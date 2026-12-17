import sys
def containsDuplicate(items):
        result = False
        duplicatevalues =[]
        for i in range(len(items)):
            for j in range(i+1, len(items)):
                if items[i] == items[j] and items[i] not in duplicatevalues:
                    duplicatevalues.append(items[i])
                    result = True
        return result, duplicatevalues
    
kind = input("Enter 'int' for numberic values or 'str' for String values: ")
kind = kind.strip().lower()
if kind !="int" and kind != "str":
     print("Wrong Type: Only 'int' or 'str' is supported...")  
     sys.exit() 

text = input("Enter input values separated with commas(,): ")
items = [x.strip() for x in text.split(",")]

if kind =="int":
     items = [int(x) for x in items]

has_duplicates, duplicatevalues = containsDuplicate(items)

print("Your list: ", items)
print("Has Duplicates: ", containsDuplicate(items))
print("Duplicates are: ", duplicatevalues)