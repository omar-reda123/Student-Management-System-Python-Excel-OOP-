# Student Management System (Python + Excel, OOP)

## 📌 Overview

The **Student Management System** is a Python-based application that manages student records using **Excel** as the storage backend.
It is implemented using **Object-Oriented Programming (OOP)** principles and leverages the `openpyxl` library for handling Excel files.

The system allows users to **add, view, search, update, and delete** student records in an easy-to-use menu-driven interface.

---

## 🎯 Objectives

* Apply **OOP concepts** (classes, encapsulation, methods).
* Practice **file handling** using Excel with `openpyxl`.
* Implement a **menu-driven program** for real-world usage.
* Showcase a practical **portfolio project** suitable for CSE students.
---

## 🛠️ Features

1. **Add Student**

   * Add new student with ID, Name, Age, and Courses.
   * Prevents duplicate IDs.

2. **Show Students**

   * Displays all student records in a tabular format.

3. **Search Student**

   * Find student details by ID.

4. **Update Student**

   * Update existing student information (Name, Age, or Courses).

5. **Delete Student**

   * Remove a student record permanently from Excel.

6. **Exit**

   * Exit the program safely.

---

## 📂 Project Structure

```
StudentManagementSystem/
│
├── students.xlsx        # Excel file (auto-created on first run)
├── main.py              # Main program (menu + class implementation)
├── requirements.txt     # Dependencies
└── README.md            # Documentation
```

---

## 🚀 Technologies Used

* **Python 3.x**
* **openpyxl** (for Excel file handling)

---

## 🔧 Installation & Setup

1. Clone or download this repository.
2. Install dependencies:

   ```bash
   pip install openpyxl
   ```
3. Run the program:

   ```bash
   python main.py
   ```

---

## 📊 Example Usage

**Menu:**

```
===== Student Management System =====
1. Add Student
2. Show Students
3. Search Student
4. Update Student
5. Delete Student
6. Exit
```

**Add Student:**

```
Enter ID: 1
Enter Name: Omar
Enter Age: 20
Enter Courses (comma separated): Math, Python
✅ Student Omar added successfully!
```

**Show Students:**

```
ID: 1 | Name: Omar | Age: 20 | Courses: Math, Python
ID: 2 | Name: Sara | Age: 19 | Courses: Physics, English
```

**Update Student:**

```
Enter Student ID to update: 1
Enter new name (or press Enter to skip): Omar Reda
Enter new age (or press Enter to skip): 21
Enter new courses (comma separated, or Enter to skip): AI, Deep Learning
✅ Student ID 1 updated successfully!
```

**Delete Student:**

```
Enter Student ID to delete: 2
🗑️ Student ID 2 deleted successfully!
```

---

## 📈 Future Improvements

* Add **data validation** for inputs.
* Export data to **CSV** or **JSON**.
* Add **statistics dashboard** (student count, average age).
* Build a **GUI version** with Tkinter, PyQt, or Streamlit.
* Convert backend to **SQLite or MongoDB** for scalability.

---

## 👤 Author

**Omar Reda**
CSE Student | Deep Learning Enthusiast
