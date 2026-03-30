#05_Feb_Collection List

#List Definition: A list is created using square brackets [] or the list() constructor,
# holding items like [1, "apple", 3.14].



# === Creating a list ===
my_list = [1, 2, 3, 4, 5]
print("=== Creating a list ===")
print("Created list:", my_list)
print()

# === Accessing elements using index ===
print("=== Accessing elements using index ===")
print("Element at index 0:", my_list[0])
print("Element at index 2:", my_list[2])
print("Last element:", my_list[-1])
print()

# === Updating list elements ===
my_list[1] = 10
print("=== Updating list elements ===")
print("Updated list after changing index 1:", my_list)
print()

# === Adding elements: append() ===
my_list.append(6)
print("=== Adding elements: append() ===")
print("After append(6):", my_list)
print()

# === Adding elements: insert() ===
my_list.insert(0, 0)
print("=== Adding elements: insert() ===")
print("After insert(0, 0):", my_list)
print()

# === Adding elements: extend() ===
extra_list = [7, 8]
my_list.extend(extra_list)
print("=== Adding elements: extend() ===")
print("After extend([7,8]):", my_list)
print()

# === Removing elements: remove() ===
my_list.remove(10)
print("=== Removing elements: remove() ===")
print("After remove(10):", my_list)
print()

# === Removing elements: pop() ===                        # pop remove the last element
popped = my_list.pop()
print("=== Removing elements: pop() ===")
print("Popped element:", popped)
print("List after pop():", my_list)
print()

# === Removing elements: clear() ===
test_list = [9, 10]
test_list.clear()
print("=== Removing elements: clear() ===")
print("After clear():", test_list)
print()

# === Finding list length using len() ===
print("=== Finding list length using len() ===")
print("Length of my_list:", len(my_list))
print()

# === Looping through a list ===
print("=== Looping through a list ===")
print("Looping through my_list:")
for item in my_list:
    print(item)
print()

# === Checking if an element exists using 'in' ===
print("=== Checking if an element exists using 'in' ===")
print("Is 5 in my_list?", 5 in my_list)
print("Is 99 in my_list?", 99 in my_list)
print()

# === Sorting a list ===
unsorted = [5, 3, 8, 1, 4]
unsorted.sort()
print("=== Sorting a list ===")
print("After sort():", unsorted)
print()

# === Reversing a list ===
unsorted.reverse()
print("=== Reversing a list ===")
print("After reverse():", unsorted)
print()

# === Copying a list ===
original = [1, 2, 3]
copied = original.copy()
print("=== Copying a list ===")
print("Original:", original)
print("Copied:", copied)
print("Are they equal?", original == copied)
