def find_largest(numbers):
    largest = numbers[0]
    for n in numbers:
        if largest<n:
            largest = n
    return largest

def find_smallest(numbers):
    smallest = numbers[0]
    for n in numbers:
        if smallest>n:
            smallest = n
    return smallest
    

text = input("Enter the numbers separated with commas: ")
numbers = [int(x.strip()) for x in text.split(",")]

print("Your List: ",numbers)
print("Largest of the list: ",find_largest(numbers))
print("Smallest of the list: ", find_smallest(numbers))