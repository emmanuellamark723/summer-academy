# Incident Reporting System for Schools

class Incident:
    def __init__(self, student_name, date, description):
        self.student_name = student_name
        self.date = date
        self.description = description

class SchoolIncidentSystem:
    def __init__(self):
        self.incidents = []

    def report_incident(self, student_name, date, description):
        incident = Incident(student_name, date, description)
        self.incidents.append(incident)
        print(f"Incident reported for {student_name} on {date}.")

    def view_all_incidents(self):
        if not self.incidents:
            print("No incidents reported yet.")
            return
        print("\n--- All Reported Incidents ---")
        for i, incident in enumerate(self.incidents, 1):
            print(f"{i}. Student: {incident.student_name}, Date: {incident.date}, Description: {incident.description}")

    def generate_report(self):
        if not self.incidents:
            print("No incidents to generate a report.")
            return
        print("\n--- Incident Report ---")
        student_count = {}
        for incident in self.incidents:
            student_count[incident.student_name] = student_count.get(incident.student_name, 0) + 1
        for student, count in student_count.items():
            print(f"Student: {student}, Incidents: {count}")

# Example Usage
school_system = SchoolIncidentSystem()

# Reporting incidents
school_system.report_incident("John Doe", "2025-08-20", "Stole a pencil from a classmate.")
school_system.report_incident("Jane Smith", "2025-08-21", "Took a book without permission.")
school_system.report_incident("John Doe", "2025-08-22", "Took lunch money from another student.")

# Viewing all incidents
school_system.view_all_incidents()

# Generating a summary report
school_system.generate_report()
