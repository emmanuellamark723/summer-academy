import os
import datetime

# File to store diary entries
DIARY_FILE = "diary.txt"

def add_entry():
    """Add a new diary entry."""
    date = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print("\nWrite your diary entry below (type 'END' on a new line to finish):")
    lines = []
    while True:
        line = input()
        if line.strip().upper() == "END":
            break
        lines.append(line)
    entry = f"\n[{date}]\n" + "\n".join(lines) + "\n" + "-" * 40 + "\n"
    with open(DIARY_FILE, "a") as file:
        file.write(entry)
    print("\nEntry saved successfully!")

def view_entries():
    """View all diary entries."""
    if not os.path.exists(DIARY_FILE):
        print("\nNo entries found!")
        return
    print("\nYour Diary Entries:")
    with open(DIARY_FILE, "r") as file:
        print(file.read())

def delete_entries():
    """Delete all diary entries."""
    if os.path.exists(DIARY_FILE):
        os.remove(DIARY_FILE)
        print("\nAll entries deleted successfully!")
    else:
        print("\nNo entries to delete!")

def main():
    """Main menu for the diary application."""
    while True:
        print("\nDiary Application")
        print("1. Add Entry")
        print("2. View Entries")
        print("3. Delete All Entries")
        print("4. Exit")
        choice = input("Choose an option (1-4): ").strip()
        if choice == "1":
            add_entry()
        elif choice == "2":
            view_entries()
        elif choice == "3":
            delete_entries()
        elif choice == "4":
            print("\nGoodbye!")
            break
        else:
            print("\nInvalid choice. Please try again.")

if __name__ == "__main__":
    main()
