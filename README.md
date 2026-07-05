# Python File Organizer
> Automatically organize your files with a single command.

## Features
- Organizes image files into the Images folder.
- Organizes document files into the Documents folder.
- Organizes spreadsheet files into the Spreadsheets folder.
- Organizes audio files into the Audio folder.
- Organizes video files into the Videos folder.
- Moves unsupported file types to the Others folder.

## Technologies Used
- Python 3
- Python Standard Library
    - `os`
    - `shutil`

## How to Run
### Prerequisites
- Python 3 installed on your computer.
### Steps
1. Download or clone this repository.
2. Open the project folder.
3. Place the files you want to organize inside the `test_files` folder.
4. Open a terminal in the project folder.
5. Run:
```bash
python organizer.py
```
6. The files will be automatically organized into their respective folders.

## Sample Output
```text
Folders created successfully!

Moved notes.docx to Documents folder.
Moved resume.pdf to Documents folder.
Moved pic1.jpg to Images folder.
Moved pic2.png to Images folder.
Moved sheet.xls to Spreadsheets folder.
Moved sheet2.csv to Spreadsheets folder.
Moved songs.mp3 to Audio folder.
Moved video.mp4 to Videos folder.
```

## Folder Structure
```text
Python-File-Organizer/
│
├── organizer.py
├── README.md
├── .gitignore
└── test_files/
    ├── Audio/
    ├── Documents/
    ├── Images/
    ├── Others/
    ├── Spreadsheets/
    └── Videos/
```

## Future Improvements
- Add a graphical user interface (GUI).
- Allow users to select any folder from their computer.
- Support drag-and-drop functionality.
- Handle duplicate file names intelligently.
- Generate a log file showing all moved files.
- Add recursive folder organization.

## Author

**Siddharth Nakkeeran**
GitHub: https://github.com/sidnsj