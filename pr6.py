
import os
from datetime import datetime

file_name = "journal.txt"

while True:

    print("\n================================")
    print("     PERSONAL JOURNAL MANAGER")
    print("================================")
    print("1. Add a New Entry")
    print("2. View All Entries")
    print("3. Search for an Entry")
    print("4. Delete All Entries")
    print("5. Exit")
    print("================================")

    choice = input("Enter your choice: ")

    if choice == "1":

        entry = input("\nEnter your journal entry: ")

        current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        with open(file_name, "a") as file:
            file.write(current_time + "|" + entry + "\n")

        print("\nEntry added successfully!")

    elif choice == "2":

        if os.path.exists(file_name):

            with open(file_name, "r") as file:
                entries = file.readlines()

            if len(entries) > 0:
                print("\nYour Journal Entries:")
                print("--------------------------------")

                for line in entries:
                    parts = line.strip().split("|", 1)

                    print("[" + parts[0] + "]")
                    print(parts[1])
                    print()

            else:
                print("No journal entries found. Start by adding a new entry!")

        else:
            print("Error: The journal file does not exist. Please add a new entry first.")

    elif choice == "3":

        if os.path.exists(file_name):

            keyword = input("\nEnter a keyword or date to search: ")

            found = False

            with open(file_name, "r") as file:
                entries = file.readlines()

            print("\nMatching Entries:")
            print("--------------------------------")

            for line in entries:

                if keyword.lower() in line.lower():

                    parts = line.strip().split("|", 1)

                    print("[" + parts[0] + "]")
                    print(parts[1])
                    print()

                    found = True

            if found == False:
                print("No entries were found for the keyword:", keyword)

        else:
            print("Error: The journal file does not exist. Please add a new entry first.")

    elif choice == "4":

        if os.path.exists(file_name):

            confirm = input(
                "\nAre you sure you want to delete all entries? (yes/no): "
            )

            if confirm.lower() == "yes":

                open(file_name, "w").close()

                print("\nAll journal entries have been deleted.")

            else:
                print("\nDelete operation cancelled.")

        else:
            print("\nNo journal entries to delete.")

    elif choice == "5":

        print("\nThank you for using Personal Journal Manager. Goodbye!")
        break

    else:

        print("\nInvalid option. Please select a valid option from the menu.")
