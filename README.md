# Command-Line Contact Book Application (Advanced Version)

## 📌 Project Description
This project is an advanced menu-driven **Command-Line Contact Book Application** developed using Python.
It allows users to manage contact information through the terminal with persistent storage using a text file.

The application supports adding contacts with multiple phone numbers, viewing all contacts, searching by name,
updating phone numbers, and deleting contacts.  
This project is developed as part of an **internship task** to demonstrate programming fundamentals,
file handling, and input validation.

------------------------------------------------

## ✨ Features
- Add new contacts
- Store up to **three phone numbers** per contact
- View all saved contacts
- Search contacts by name (case-insensitive & partial match)
- Update primary phone number by contact name
- Delete contact by name
- Persistent storage using a text file
- Menu-driven command-line interface

------------------------------------------------

## 📞 Validation Rules
### Phone Number
- Must contain **only digits**
- Must be **exactly 10 digits**
- Must start with **6, 7, 8, or 9**

### Email
- Must end with **`.com`**
- User is prompted to re-enter if invalid

---------------------------------------------------

## 🛠 Technologies Used
- Python
- File Handling (Text Files)

---------------------------------------------------

## How to run this project

- Ensure Python is installed on your system.

- Open Command Prompt / Terminal.

- Navigate to the project directory

- command->'python conatact_book.py'

---------------------------------------------------------


## 📁 Project Structure
```text
contact_book/
│
├── contact_book.py
├── contacts.txt
└── README.md
