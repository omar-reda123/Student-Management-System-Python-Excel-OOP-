#imports
import pandas as pd
import openpyxl as op
from typing import List, Dict



#Program (CRUD)

class Student_Management_System():
    def __init__(self,file_path:str)->None:
        self.file_path=file_path
        try:
            self.students=pd.read_excel(self.file_path)
            print("File Found")
            print(self.students.head())
        except FileNotFoundError:
            print("File not found, building file now........")
            self.students=pd.DataFrame(columns=['Student_ID','Student_Name','Student_Age','Student_Courses',])
            self.students.to_excel(self.file_path, index=False)



    def Add_Stdudent(self,ID:int,Name:str,Age:int,Courses:List[str])->None:
        self.students=pd.read_excel(self.file_path)
        is_id_exists=self.students['Student_ID'].isin([ID]).any()

        if (is_id_exists):
            print("This ID already exists!!!, please try again......")
        else:
            Students_Dict={
                'Student_ID':ID,
                'Student_Name':Name,
                'Student_Age':Age,
                'Student_Courses':Courses,
            }
            self.students=pd.concat([self.students,pd.DataFrame([Students_Dict])],ignore_index=True)
            self.students.to_excel(self.file_path, index=False)
            print(f"{Name} added to the database susscessfully!!!!!!")


 
    def Search_Student(self,ID:int):            
        is_id_exists=self.students['Student_ID'].isin([ID]).any()
        if (is_id_exists):
            row = self.students.loc[self.students["Student_ID"] == ID] 
            print("\n🎓 Student Data:\n")
            print(row.to_string(index=False))
        
        else:
            print("This ID does not exist!!!!")

    def Show_Students(self):
        print("All student information.......")
        print(self.students)
        
    
    def Delete_Student(self,ID:int):
        is_id_exists=self.students['Student_ID'].isin([ID]).any()
        if (is_id_exists):
            index_id=self.students[self.students['Student_ID']==ID].index
            self.students=self.students.drop(index_id)
            print(f"✅ Student with ID {ID} deleted successfully.")
            self.students.to_excel(self.file_path, index=False)
        else:
            print("This ID does not exist!!!!")

    def Update_Student(self, ID: int, updates: dict):
        is_id_exists=self.students['Student_ID'].isin([ID]).any()
        if (is_id_exists):
            index_id=self.students[self.students['Student_ID']==ID].index[0]
            for field, new_value in updates.items():
                if field in self.students.columns:
                    old_value = self.students.at[index_id, field]
                    self.students.at[index_id, field] = new_value
                    print(f"📝 {field}: {old_value} → {new_value}")
                else:
                    print(f"⚠️ '{field}' not found in columns.")

            self.students.to_excel(self.file_path, index=False)
            print(f"✅ Student with ID {ID} updated successfully.")
        else:
            print("This ID does not exist!!!!")

if __name__ == "__main__":
    system = Student_Management_System(r"D:\programming\python\Final Project\students.xlsx")

    while True:
        print("\n===== 🎓 Student Management System =====")
        print("1️⃣  Add Student")
        print("2️⃣  Show All Students")
        print("3️⃣  Search Student by ID")
        print("4️⃣  Update Student Info")
        print("5️⃣  Delete Student")
        print("6️⃣  Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            ID = int(input("Enter ID: "))
            Name = input("Enter Name: ")
            Age = int(input("Enter Age: "))
            Courses = input("Enter Courses (comma separated): ").split(",")
            system.Add_Stdudent(ID, Name, Age, Courses)

        elif choice == "2":
            system.Show_Students()

        elif choice == "3":
            ID = int(input("Enter Student ID to search: "))
            system.Search_Student(ID)

        elif choice == "4":
            ID = int(input("Enter Student ID to update: "))
            field = input("Enter field to update (Student_Name, Student_Age, Student_Courses): ")
            value = input("Enter new value: ")

            # Handle type casting for specific fields
            if field == "Student_Age":
                value = int(value)
            elif field == "Student_Courses":
                value = value.split(",")

            system.Update_Student(ID, {field: value})

        elif choice == "5":
            ID = int(input("Enter Student ID to delete: "))
            system.Delete_Student(ID)

        elif choice == "6":
            print("👋 Exiting system... Goodbye!")
            break

        else:
            print("⚠️ Invalid choice! Please try again.")








            





        


