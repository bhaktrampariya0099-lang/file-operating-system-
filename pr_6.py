
import os
from datetime import datetime


class JournalManager:

    FILE_NAME = "journal.txt"

    def add_entry(self):
        try:
            entry = input("\nEnter your journal entry: ")

            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            with open(self.FILE_NAME, "a") as file:
                file.write(f"[{timestamp}]\n")
                file.write(entry + "\n\n")

            print("\nEntry added successfully!")

        except PermissionError:
            print("Error: Permission denied while writing to file.")

        except OSError as e:
            print("File Error:", e)

    def view_entries(self):
        try:
            with open(self.FILE_NAME, "r") as file:
                content = file.read()

                if content.strip():
                    print("\nYour Journal Entries:")
                    print("--------------------------------")
                    print(content)
                else:
                    print("No journal entries found. Start by adding a new entry!")

        except FileNotFoundError:
            print("No journal entries found. Start by adding a new entry!")

        except PermissionError:
            print("Error: Permission denied while reading the file.")

    def search_entry(self):
        keyword = input("\nEnter a keyword or date to search: ").lower()

        try:
            with open(self.FILE_NAME, "r") as file:
                lines = file.readlines()

            matches = []
            current_entry = []

            for line in lines:
                if line.startswith("[") and current_entry:
                    entry_text = "".join(current_entry)

                    if keyword in entry_text.lower():
                        matches.append(entry_text)

                    current_entry = []

                current_entry.append(line)

            if current_entry:
                entry_text = "".join(current_entry)

                if keyword in entry_text.lower():
                    matches.append(entry_text)

            if matches:
                print("\nMatching Entries:")
                print("--------------------------------")
                for entry in matches:
                    print(entry)
            else:
                print(f"No entries were found for the keyword: {keyword}")

        except FileNotFoundError:
            print("Error: The journal file does not exist. Please add a new entry first.")

        except PermissionError:
            print("Error: Permission denied while reading the file.")

    def delete_all_entries(self):
        if not os.path.exists(self.FILE_NAME):
            print("No journal entries to delete.")
            return

        confirmation = input(
            "\nAre you sure you want to delete all entries? (yes/no): "
        ).lower()

        if confirmation == "yes":
            try:
                with open(self.FILE_NAME, "w"):
                    pass

                os.remove(self.FILE_NAME)

                print("All journal entries have been deleted.")

            except PermissionError:
                print("Error: Permission denied while deleting the file.")

            except OSError as e:
                print("File Error:", e)

        else:
            print("Deletion cancelled.")

    def create_file(self):
        try:
            with open(self.FILE_NAME, "x"):
                pass
            print("Journal file created successfully!")

        except FileExistsError:
            pass

        except PermissionError:
            print("Error: Permission denied while creating the file.")

        except OSError as e:
            print("File Error:", e)


def main():

    journal = JournalManager()

    journal.create_file()

    while True:

        print("\n================================")
        print(" Welcome to Personal Journal Manager!")
        print("================================")
        print("Please select an option:\n")

        print("1. Add a New Entry")
        print("2. View All Entries")
        print("3. Search for an Entry")
        print("4. Delete All Entries")
        print("5. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            journal.add_entry()

        elif choice == "2":
            journal.view_entries()

        elif choice == "3":
            journal.search_entry()

        elif choice == "4":
            journal.delete_all_entries()

        elif choice == "5":
            print("\nThank you for using Personal Journal Manager. Goodbye!")
            break

        else:
            print("\nInvalid option. Please select a valid option from the menu.")


if __name__ == "__main__":
    main()
