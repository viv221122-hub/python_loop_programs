print("STRING AND LIST PROGRAM STARTED")
# ================= STRING PROGRAMS =================

# 1. Take a string input and print its length
def string_length():
    text = input("Enter a string: ")
    print("Length of string:", len(text))


# 2. Convert a sentence to lowercase
def lowercase_string():
    text = input("Enter a sentence: ")
    print("Lowercase:", text.lower())


# 3. Replace spaces with underscores
def replace_spaces():
    text = input("Enter a string: ")
    print("Updated String:", text.replace(" ", "_"))


# 4. Extract first and last character
def first_last_character():
    text = input("Enter a string: ")

    if len(text) > 0:
        print("First Character:", text[0])
        print("Last Character:", text[-1])
    else:
        print("String is empty.")


# 5. Reverse a string using slicing
def reverse_string():
    text = input("Enter a string: ")
    print("Reversed String:", text[::-1])


# 6. Count how many times a letter appears
def count_letter():
    text = input("Enter a string: ")
    letter = input("Enter a letter: ")
    print("Occurrences:", text.count(letter))


# 7. Check if a word is present in a sentence
def check_word():
    sentence = input("Enter a sentence: ")
    word = input("Enter a word to search: ")

    if word.lower() in sentence.lower().split():
        print("Word is present.")
    else:
        print("Word is not present.")


# 8. Print name and age using f-string
def f_string_formatting():
    name = input("Enter your name: ")
    age = int(input("Enter your age: "))
    print(f"My name is {name} and I am {age} years old.")


# 9. Remove extra spaces from start and end
def remove_spaces():
    text = input("Enter a string: ")
    print("Updated String:", text.strip())


# 10. Join a list of words using -
def join_words():
    words = input("Enter words separated by spaces: ").split()
    result = "-".join(words)
    print("Joined String:", result)


# ================= LIST PROGRAMS =================

# 11. Create a list of 5 favorite movies
def create_movie_list():
    movies = ["3 Idiots", "Dangal", "PK", "Sholay", "Jawan"]
    print("Favorite Movies:", movies)


# 12. Add a new movie to the list
def add_movie():
    movies = ["3 Idiots", "Dangal", "PK", "Sholay", "Jawan"]
    movie = input("Enter a new movie: ")
    movies.append(movie)
    print("Updated Movie List:", movies)


# 13. Remove the first movie from the list
def remove_movie():
    movies = ["3 Idiots", "Dangal", "PK", "Sholay", "Jawan"]
    movies.pop(0)
    print("Updated Movie List:", movies)


# 14. Sort a list in ascending order
def sort_numbers():
    numbers = [50, 10, 40, 20, 30]
    numbers.sort()
    print("Sorted List:", numbers)


# 15. Reverse a list
def reverse_list():
    numbers = [10, 20, 30, 40, 50]
    numbers.reverse()
    print("Reversed List:", numbers)


# 16. Find the largest number in a list
def largest_number():
    numbers = [10, 50, 30, 80, 20]
    print("Largest Number:", max(numbers))


# 17. Merge two lists into one
def merge_lists():
    list1 = [10, 20, 30]
    list2 = [40, 50, 60]
    merged_list = list1 + list2
    print("Merged List:", merged_list)


# 18. Access last element without using index number
def last_element():
    numbers = [10, 20, 30, 40, 50]
    print("Last Element:", numbers[-1])


# 19. Create nested list and access inner element
def nested_list():
    data = [
        [10, 20, 30],
        [40, 50, 60],
        [70, 80, 90]
    ]

    print("Nested List:", data)
    print("Specific Inner Element:", data[1][1])


# 20. Count how many times an element appears
def count_element():
    numbers = [10, 20, 10, 30, 10, 40, 20]
    element = int(input("Enter element to count: "))
    print("Occurrences:", numbers.count(element))


# ================= MAIN MENU =================

while True:
    print("\n===== PYTHON STRING AND LIST PROGRAMS =====")

    print("\n--- STRING PROGRAMS ---")
    print("1. Find Length of String")
    print("2. Convert String to Lowercase")
    print("3. Replace Spaces with Underscores")
    print("4. First and Last Character")
    print("5. Reverse a String")
    print("6. Count Letter Occurrences")
    print("7. Check Word in Sentence")
    print("8. Name and Age using f-string")
    print("9. Remove Extra Spaces")
    print("10. Join Words using Hyphen")

    print("\n--- LIST PROGRAMS ---")
    print("11. Create Favorite Movie List")
    print("12. Add New Movie")
    print("13. Remove First Movie")
    print("14. Sort Numbers")
    print("15. Reverse a List")
    print("16. Find Largest Number")
    print("17. Merge Two Lists")
    print("18. Access Last Element")
    print("19. Nested List")
    print("20. Count Element Occurrences")

    print("\n0. Exit")

    choice = input("\nEnter your choice: ")

    try:
        if choice == "1":
            string_length()
        elif choice == "2":
            lowercase_string()
        elif choice == "3":
            replace_spaces()
        elif choice == "4":
            first_last_character()
        elif choice == "5":
            reverse_string()
        elif choice == "6":
            count_letter()
        elif choice == "7":
            check_word()
        elif choice == "8":
            f_string_formatting()
        elif choice == "9":
            remove_spaces()
        elif choice == "10":
            join_words()
        elif choice == "11":
            create_movie_list()
        elif choice == "12":
            add_movie()
        elif choice == "13":
            remove_movie()
        elif choice == "14":
            sort_numbers()
        elif choice == "15":
            reverse_list()
        elif choice == "16":
            largest_number()
        elif choice == "17":
            merge_lists()
        elif choice == "18":
            last_element()
        elif choice == "19":
            nested_list()
        elif choice == "20":
            count_element()
        elif choice == "0":
            print("Program exited successfully!")
            break
        else:
            print("Invalid choice! Please try again.")

    except ValueError:
        print("Please enter a valid value.")
