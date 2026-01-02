import pandas as pd
import os
from datetime import datetime

class StudentManagementSystem:
    def __init__(self, filename='students.csv'):
        self.filename = filename
        self.columns = [
            'Admission_Number', 'Name', 'Phone_Number', 'Parent_Name', 
            'Parent_Phone', 'Date_of_Admission', 'Admitted_Standard', 
            'Current_Standard', 'Height_cm', 'Weight_kg', 'Blood_Group',
            'Exam_Name', 'Result'
        ]
        self.load_data()
    
    def load_data(self):
        """Load student data from CSV file"""
        if os.path.exists(self.filename):
            self.df = pd.read_csv(self.filename)
            print(f"✓ Loaded {len(self.df)} student records\n")
        else:
            self.df = pd.DataFrame(columns=self.columns)
            print("✓ Created new student database\n")
    
    def save_data(self):
        """Save student data to CSV file"""
        self.df.to_csv(self.filename, index=False)
        print("✓ Data saved successfully!\n")
    
    def generate_admission_number(self):
        """Generate unique admission number"""
        year = datetime.now().year
        if len(self.df) == 0:
            num = 1
        else:
            num = len(self.df) + 1
        return f"ADM{year}{num:04d}"
    
    def add_student(self):
        """Add a new student record"""
        print("\n" + "="*60)
        print("ADD NEW STUDENT".center(60))
        print("="*60)
        
        admission_number = self.generate_admission_number()
        print(f"\nGenerated Admission Number: {admission_number}")
        
        # Collect student information
        name = input("\nEnter Student Name: ").strip()
        phone = input("Enter Phone Number: ").strip()
        parent_name = input("Enter Parent Name: ").strip()
        parent_phone = input("Enter Parent Phone: ").strip()
        date_admission = input("Enter Date of Admission (YYYY-MM-DD): ").strip()
        admitted_std = input("Enter Admitted Standard (e.g., 1st, 2nd): ").strip()
        current_std = input("Enter Current Standard: ").strip()
        height = input("Enter Height (cm): ").strip()
        weight = input("Enter Weight (kg): ").strip()
        
        print("\nBlood Group Options: A+, A-, B+, B-, O+, O-, AB+, AB-")
        blood_group = input("Enter Blood Group: ").strip()
        
        exam_name = input("Enter Latest Exam Name: ").strip()
        result = input("Enter Result: ").strip()
        
        # Create new student record
        new_student = {
            'Admission_Number': admission_number,
            'Name': name,
            'Phone_Number': phone,
            'Parent_Name': parent_name,
            'Parent_Phone': parent_phone,
            'Date_of_Admission': date_admission,
            'Admitted_Standard': admitted_std,
            'Current_Standard': current_std,
            'Height_cm': height,
            'Weight_kg': weight,
            'Blood_Group': blood_group,
            'Exam_Name': exam_name,
            'Result': result
        }
        
        # Add to dataframe
        self.df = pd.concat([self.df, pd.DataFrame([new_student])], ignore_index=True)
        self.save_data()
        
        print(f"\n✓ Student '{name}' added successfully!")
        print(f"  Admission Number: {admission_number}")
    
    def search_student(self):
        """Search for a student by admission number"""
        print("\n" + "="*60)
        print("SEARCH STUDENT".center(60))
        print("="*60)
        
        admission_number = input("\nEnter Admission Number: ").strip()
        
        student = self.df[self.df['Admission_Number'] == admission_number]
        
        if student.empty:
            print(f"\n✗ No student found with Admission Number: {admission_number}")
            return None
        
        return student.iloc[0]
    
    def display_student(self, student):
        """Display student details"""
        print("\n" + "="*60)
        print("STUDENT DETAILS".center(60))
        print("="*60)
        
        print(f"\n1.  Admission Number : {student['Admission_Number']}")
        print(f"2.  Name             : {student['Name']}")
        print(f"3.  Phone Number     : {student['Phone_Number']}")
        print(f"4.  Parent Name      : {student['Parent_Name']}")
        print(f"5.  Parent Phone     : {student['Parent_Phone']}")
        print(f"6.  Date of Admission: {student['Date_of_Admission']}")
        print(f"7.  Admitted Standard: {student['Admitted_Standard']}")
        print(f"8.  Current Standard : {student['Current_Standard']}")
        print(f"9.  Height           : {student['Height_cm']} cm")
        print(f"10. Weight           : {student['Weight_kg']} kg")
        print(f"11. Blood Group      : {student['Blood_Group']}")
        print(f"12. Exam Name        : {student['Exam_Name']}")
        print(f"13. Result           : {student['Result']}")
        print("="*60)
    
    def update_student(self):
        """Update student record"""
        student = self.search_student()
        
        if student is None:
            return
        
        self.display_student(student)
        
        print("\nOPTIONS:")
        print("1. Edit/Update Record")
        print("2. Delete Record")
        print("3. Go Back")
        
        choice = input("\nEnter your choice (1-3): ").strip()
        
        if choice == '1':
            self.edit_student(student['Admission_Number'])
        elif choice == '2':
            self.delete_student(student['Admission_Number'])
        elif choice == '3':
            return
        else:
            print("\n✗ Invalid choice!")
    
    def edit_student(self, admission_number):
        """Edit specific field of student record"""
        print("\n" + "="*60)
        print("UPDATE STUDENT RECORD".center(60))
        print("="*60)
        
        print("\nSelect field to update:")
        print("1.  Name")
        print("2.  Phone Number")
        print("3.  Parent Name")
        print("4.  Parent Phone")
        print("5.  Date of Admission")
        print("6.  Admitted Standard")
        print("7.  Current Standard")
        print("8.  Height")
        print("9.  Weight")
        print("10. Blood Group")
        print("11. Exam Name")
        print("12. Result")
        print("13. Update All Fields")
        print("0.  Cancel")
        
        field_choice = input("\nEnter field number: ").strip()
        
        field_map = {
            '1': 'Name',
            '2': 'Phone_Number',
            '3': 'Parent_Name',
            '4': 'Parent_Phone',
            '5': 'Date_of_Admission',
            '6': 'Admitted_Standard',
            '7': 'Current_Standard',
            '8': 'Height_cm',
            '9': 'Weight_kg',
            '10': 'Blood_Group',
            '11': 'Exam_Name',
            '12': 'Result'
        }
        
        if field_choice == '0':
            return
        elif field_choice == '13':
            # Update all fields
            idx = self.df[self.df['Admission_Number'] == admission_number].index[0]
            
            self.df.at[idx, 'Name'] = input("Enter Name: ").strip()
            self.df.at[idx, 'Phone_Number'] = input("Enter Phone Number: ").strip()
            self.df.at[idx, 'Parent_Name'] = input("Enter Parent Name: ").strip()
            self.df.at[idx, 'Parent_Phone'] = input("Enter Parent Phone: ").strip()
            self.df.at[idx, 'Date_of_Admission'] = input("Enter Date of Admission (YYYY-MM-DD): ").strip()
            self.df.at[idx, 'Admitted_Standard'] = input("Enter Admitted Standard: ").strip()
            self.df.at[idx, 'Current_Standard'] = input("Enter Current Standard: ").strip()
            self.df.at[idx, 'Height_cm'] = input("Enter Height (cm): ").strip()
            self.df.at[idx, 'Weight_kg'] = input("Enter Weight (kg): ").strip()
            self.df.at[idx, 'Blood_Group'] = input("Enter Blood Group: ").strip()
            self.df.at[idx, 'Exam_Name'] = input("Enter Exam Name: ").strip()
            self.df.at[idx, 'Result'] = input("Enter Result: ").strip()
            
            self.save_data()
            print("\n✓ All fields updated successfully!")
        elif field_choice in field_map:
            field_name = field_map[field_choice]
            new_value = input(f"Enter new value for {field_name.replace('_', ' ')}: ").strip()
            
            # Update the field
            idx = self.df[self.df['Admission_Number'] == admission_number].index[0]
            self.df.at[idx, field_name] = new_value
            
            self.save_data()
            print(f"\n✓ {field_name.replace('_', ' ')} updated successfully!")
        else:
            print("\n✗ Invalid choice!")
    
    def delete_student(self, admission_number):
        """Delete student record"""
        confirm = input(f"\nAre you sure you want to delete this record? (yes/no): ").strip().lower()
        
        if confirm == 'yes':
            self.df = self.df[self.df['Admission_Number'] != admission_number]
            self.save_data()
            print("\n✓ Student record deleted successfully!")
        else:
            print("\n✗ Deletion cancelled")
    
    def view_all_students(self):
        """Display all students"""
        print("\n" + "="*60)
        print("ALL STUDENTS".center(60))
        print("="*60)
        
        if len(self.df) == 0:
            print("\nNo student records found!")
            return
        
        print(f"\nTotal Students: {len(self.df)}\n")
        
        for idx, row in self.df.iterrows():
            print(f"{idx+1}. {row['Name']} (ID: {row['Admission_Number']}) - Class: {row['Current_Standard']}")
        
        print("\n" + "="*60)
    
    def main_menu(self):
        """Display main menu and handle user choices"""
        while True:
            print("\n" + "="*60)
            print("STUDENT MANAGEMENT SYSTEM".center(60))
            print("="*60)
            print("\n1. Add New Student")
            print("2. Search & Manage Student")
            print("3. View All Students")
            print("4. Exit")
            
            choice = input("\nEnter your choice (1-4): ").strip()
            
            if choice == '1':
                self.add_student()
            elif choice == '2':
                self.update_student()
            elif choice == '3':
                self.view_all_students()
            elif choice == '4':
                print("\n" + "="*60)
                print("Thank you for using Student Management System!".center(60))
                print("="*60 + "\n")
                break
            else:
                print("\n✗ Invalid choice! Please try again.")
            
            input("\nPress Enter to continue...")

# Run the application
if __name__ == "__main__":
    sms = StudentManagementSystem()
    sms.main_menu()