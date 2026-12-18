# Automatic File Organizer

A Python-based file organization tool that automatically sorts files into different folders based on their extensions.

## Features

- Automatically identifies file types.
- Organizes images, documents, videos, and music.
- Creates category folders automatically.
- Supports unknown file types using an Others folder.
- Prevents duplicate filename overwriting.
- Provides a preview before moving files.
- Asks for user confirmation before organizing.
- Includes basic error handling.

## Technologies Used

- Python
- os module
- shutil module
- pathlib module

## Project Structure

```text
File_Organizer_Project/
│
├── file_organizer.py
└── README.md
```

## How to Run

1. Install Python on your computer.
2. Download or clone this repository.
3. Open the project folder in VS Code.
4. Run the following command:

```bash
python file_organizer.py
```

## How It Works

1. Selects the target folder.
2. Reads the files inside it.
3. Identifies file extensions.
4. Determines the appropriate category.
5. Displays a preview of the organization.
6. Requests user confirmation.
7. Moves files into their respective folders.

## Learning Outcomes

This project helped me practise:

- Python file handling.
- Directory management.
- Conditional statements and loops.
- Functions and exception handling.
- Basic automation using Python.

## Author

Created as a Python learning project.