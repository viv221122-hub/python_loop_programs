print("FILE HANDLING PROGRAM STARTED")
import csv
import shutil
from collections import Counter

# 1. Read a file and display its contents
def read_file():
    with open("sample.txt", "r") as file:
        print(file.read())


# 2. Count the number of lines in a file
def count_lines():
    with open("sample.txt", "r") as file:
        lines = file.readlines()
        print("Total lines:", len(lines))


# 3. Count how many times each word appears in a file
def count_words():
    with open("sample.txt", "r") as file:
        words = file.read().lower().split()
        word_count = Counter(words)

        for word, count in word_count.items():
            print(word, ":", count)


# 4. Write 5 user-entered sentences to a file
def write_sentences():
    with open("sentences.txt", "w") as file:
        for i in range(5):
            sentence = input("Enter sentence: ")
            file.write(sentence + "\n")

    print("Sentences saved successfully!")


# 5. Append a list of strings to an existing file
def append_strings():
    strings = ["Python\n", "Java\n", "C++\n", "JavaScript\n"]

    with open("sample.txt", "a") as file:
        file.writelines(strings)

    print("Strings appended successfully!")


# 6. Print only lines containing a specific word
def search_word():
    word = input("Enter word to search: ")

    with open("sample.txt", "r") as file:
        for line in file:
            if word.lower() in line.lower():
                print(line, end="")


# 7. Replace a specific word in a file
def replace_word():
    old_word = input("Enter word to replace: ")
    new_word = input("Enter new word: ")

    with open("sample.txt", "r") as file:
        content = file.read()

    content = content.replace(old_word, new_word)

    with open("sample.txt", "w") as file:
        file.write(content)

    print("Word replaced successfully!")


# 8. Merge two text files into a third file
def merge_files():
    with open("file1.txt", "r") as file1:
        content1 = file1.read()

    with open("file2.txt", "r") as file2:
        content2 = file2.read()

    with open("merged.txt", "w") as file3:
        file3.write(content1 + "\n" + content2)

    print("Files merged successfully!")


# 9. Read a CSV file and display formatted content
def read_csv():
    with open("data.csv", "r", newline="") as file:
        reader = csv.reader(file)

        for row in reader:
            print(" | ".join(row))


# 10. Back up a file by copying its contents
def backup_file():
    shutil.copy("sample.txt", "backup.txt")
    print("Backup created successfully!")


# Main Menu
while True:
    print("\n===== FILE HANDLING PROGRAMS =====")
    print("1. Read a file")
    print("2. Count lines in a file")
    print("3. Count word occurrences")
    print("4. Write 5 sentences")
    print("5. Append strings to a file")
    print("6. Search lines containing a word")
    print("7. Replace a word in a file")
    print("8. Merge two files")
    print("9. Read CSV file")
    print("10. Create file backup")
    print("0. Exit")

    choice = input("\nEnter your choice: ")

    try:
        if choice == "1":
            read_file()
        elif choice == "2":
            count_lines()
        elif choice == "3":
            count_words()
        elif choice == "4":
            write_sentences()
        elif choice == "5":
            append_strings()
        elif choice == "6":
            search_word()
        elif choice == "7":
            replace_word()
        elif choice == "8":
            merge_files()
        elif choice == "9":
            read_csv()
        elif choice == "10":
            backup_file()
        elif choice == "0":
            print("Program exited successfully!")
            break
        else:
            print("Invalid choice! Please try again.")

    except FileNotFoundError:
        print("Error: File not found!")

    except Exception as e:
        print("Error:", e)
