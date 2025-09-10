import csv

def report_incident():
    print("Welcome to the Anonymous Reporting System")
    print("Your identity will remain confidential.")
    
    # Collecting details
    incident_date = input("Enter the date of the incident (YYYY-MM-DD): ")
    location = input("Enter the location of the incident: ")
    description = input("Describe the incident (be as detailed as possible): ")
    
    # Saving the report
    with open("incident_reports.csv", mode="a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([incident_date, location, description])
    
    print("\nThank you for your report. It has been recorded.")

report_incident()