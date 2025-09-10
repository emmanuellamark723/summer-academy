# A simple theft reporting and tracking system

# Database to store theft reports
theft_reports = []

# Function to report a theft
def report_theft(student_name, item_stolen, location, date):
    report = {
        "Student Name": student_name,
        "Item Stolen": item_stolen,
        "Location": location,
        "Date": date
    }
    theft_reports.append(report)
    print(f"Theft reported successfully for {student_name}.")

# Function to view all theft reports
def view_reports():
    if not theft_reports:
        print("No theft reports available.")
    else:
        print("\n--- Theft Reports ---")
        for i, report in enumerate(theft_reports, 1):
            print(f"{i}. Student: {report['Student Name']}, Item: {report['Item Stolen']}, "
                  f"Location: {report['Location']}, Date: {report['Date']}")

# Function to search reports by student name
def search_reports(student_name):
    results = [report for report in theft_reports if report["Student Name"].lower() == student_name.lower()]
    if not results:
        print(f"No reports found for {student_name}.")
    else:
        print(f"\n--- Reports for {student_name} ---")
        for report in results:
            print(f"Item: {report['Item Stolen']}, Location: {report['Location']}, Date: {report['Date']}")

# Menu for the system 
def menu():
    while True:
        print("\n--- Theft Reporting System ---")
        print("1. Report a Theft")
        print("2. View All Reports")
        print("3. Search Reports by Student Name")
        print("4. Exit")
        
        choice = input("Enter your choice (1-4): ")
        
        if choice == "1":
            name = input("Enter student name: ")
            item = input("Enter item stolen: ")
            location = input("Enter location of theft: ")
            date = input("Enter date of theft (YYYY-MM-DD): ")
            report_theft(name, item, location, date)
        elif choice == "2":
            view_reports()
        elif choice == "3":
            name = input("Enter student name to search: ")
            search_reports(name)
        elif choice == "4":
            print("Exiting the system. Stay safe!")
            break
        else:
            print("Invalid choice. Please try again.")

# Run the system
menu()
