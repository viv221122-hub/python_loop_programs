print("TUPLE, SET AND DICTIONARY PROGRAM STARTED")
# ================= TUPLE PROGRAMS =================

# 1. Create a tuple with 5 numbers
def create_tuple():
    numbers = (10, 20, 30, 40, 50)
    print("Tuple:", numbers)


# 2. Access the third element in a tuple
def access_tuple():
    numbers = (10, 20, 30, 40, 50)
    print("Third element:", numbers[2])


# 3. Unpack a tuple into separate variables
def unpack_tuple():
    data = (10, 20, 30)
    a, b, c = data
    print("A:", a)
    print("B:", b)
    print("C:", c)


# ================= SET PROGRAMS =================

# 4. Create a set of 5 fruits
def create_set():
    fruits = {"Apple", "Banana", "Mango", "Orange", "Grapes"}
    print("Fruit Set:", fruits)


# 5. Add a new fruit to the set
def add_fruit():
    fruits = {"Apple", "Banana", "Mango"}
    fruits.add("Orange")
    print("Updated Set:", fruits)


# 6. Remove an element from a set
def remove_element():
    numbers = {10, 20, 30, 40, 50}
    numbers.remove(30)
    print("Updated Set:", numbers)


# 7. Find union of two sets
def union_sets():
    set1 = {1, 2, 3}
    set2 = {3, 4, 5}
    print("Union:", set1.union(set2))


# 8. Find intersection of two sets
def intersection_sets():
    set1 = {1, 2, 3, 4}
    set2 = {3, 4, 5, 6}
    print("Intersection:", set1.intersection(set2))


# 9. Check if one set is subset of another
def check_subset():
    set1 = {1, 2}
    set2 = {1, 2, 3, 4}

    if set1.issubset(set2):
        print("Set1 is a subset of Set2")
    else:
        print("Set1 is not a subset of Set2")


# 10. Remove duplicates from a list using set
def remove_duplicates():
    numbers = [10, 20, 10, 30, 20, 40, 30]
    unique_numbers = set(numbers)
    print("Original List:", numbers)
    print("After Removing Duplicates:", unique_numbers)


# ================= DICTIONARY PROGRAMS =================

# 11. Create a dictionary storing student names and marks
def create_dictionary():
    students = {
        "Rahul": 85,
        "Amit": 90,
        "Priya": 95
    }
    print("Student Dictionary:", students)


# 12. Add a new key-value pair to a dictionary
def add_dictionary():
    students = {"Rahul": 85, "Amit": 90}
    students["Priya"] = 95
    print("Updated Dictionary:", students)


# 13. Delete a key-value pair from a dictionary
def delete_dictionary():
    students = {"Rahul": 85, "Amit": 90, "Priya": 95}
    del students["Amit"]
    print("Updated Dictionary:", students)


# 14. Merge two dictionaries
def merge_dictionary():
    dict1 = {"A": 10, "B": 20}
    dict2 = {"C": 30, "D": 40}

    merged = {**dict1, **dict2}
    print("Merged Dictionary:", merged)


# 15. Check if a key exists in a dictionary
def check_key():
    students = {"Rahul": 85, "Amit": 90, "Priya": 95}
    key = input("Enter student name: ")

    if key in students:
        print("Key exists. Marks:", students[key])
    else:
        print("Key does not exist.")


# 16. Count word frequency using a dictionary
def word_frequency():
    text = input("Enter a string: ")
    words = text.lower().split()

    frequency = {}

    for word in words:
        frequency[word] = frequency.get(word, 0) + 1

    print("Word Frequency:", frequency)


# 17. Find the key with maximum value
def maximum_value():
    marks = {"Rahul": 85, "Amit": 90, "Priya": 95}

    key = max(marks, key=marks.get)
    print("Maximum Value Key:", key)
    print("Maximum Marks:", marks[key])


# 18. Reverse keys and values in a dictionary
def reverse_dictionary():
    data = {"A": 10, "B": 20, "C": 30}

    reversed_data = {value: key for key, value in data.items()}
    print("Original Dictionary:", data)
    print("Reversed Dictionary:", reversed_data)


# 19. Update the value for a specific key
def update_dictionary():
    students = {"Rahul": 85, "Amit": 90}

    key = input("Enter student name to update: ")

    if key in students:
        marks = int(input("Enter new marks: "))
        students[key] = marks
        print("Updated Dictionary:", students)
    else:
        print("Student not found.")


# 20. Convert a list of tuples into a dictionary
def list_to_dictionary():
    data = [("A", 10), ("B", 20), ("C", 30)]

    result = dict(data)
    print("List of Tuples:", data)
    print("Converted Dictionary:", result)


# ================= MAIN MENU =================

while True:
    print("\n===== TUPLE, SET AND DICTIONARY PROGRAMS =====")

    print("\n--- TUPLE PROGRAMS ---")
    print("1. Create a Tuple")
    print("2. Access Third Element")
    print("3. Unpack a Tuple")

    print("\n--- SET PROGRAMS ---")
    print("4. Create a Set")
    print("5. Add a Fruit")
    print("6. Remove an Element")
    print("7. Union of Two Sets")
    print("8. Intersection of Two Sets")
    print("9. Check Subset")
    print("10. Remove Duplicates")

    print("\n--- DICTIONARY PROGRAMS ---")
    print("11. Create a Dictionary")
    print("12. Add Key-Value Pair")
    print("13. Delete Key-Value Pair")
    print("14. Merge Two Dictionaries")
    print("15. Check if Key Exists")
    print("16. Word Frequency")
    print("17. Find Maximum Value")
    print("18. Reverse Dictionary")
    print("19. Update Dictionary Value")
    print("20. Convert List of Tuples to Dictionary")

    print("\n0. Exit")

    choice = input("\nEnter your choice: ")

    try:
        if choice == "1":
            create_tuple()
        elif choice == "2":
            access_tuple()
        elif choice == "3":
            unpack_tuple()
        elif choice == "4":
            create_set()
        elif choice == "5":
            add_fruit()
        elif choice == "6":
            remove_element()
        elif choice == "7":
            union_sets()
        elif choice == "8":
            intersection_sets()
        elif choice == "9":
            check_subset()
        elif choice == "10":
            remove_duplicates()
        elif choice == "11":
            create_dictionary()
        elif choice == "12":
            add_dictionary()
        elif choice == "13":
            delete_dictionary()
        elif choice == "14":
            merge_dictionary()
        elif choice == "15":
            check_key()
        elif choice == "16":
            word_frequency()
        elif choice == "17":
            maximum_value()
        elif choice == "18":
            reverse_dictionary()
        elif choice == "19":
            update_dictionary()
        elif choice == "20":
            list_to_dictionary()
        elif choice == "0":
            print("Program exited successfully!")
            break
        else:
            print("Invalid choice! Please try again.")

    except (ValueError, KeyError) as e:
        print("Error:", e)
