# Personal Journal Manager

A simple command-line journal application written in Python. It lets you add timestamped journal entries, view them, search through them, and delete them, all stored in a plain text file.

**Author:** Krish
**Guided by:** Girish Sir

---

## Features

- **Add a New Entry**: saves your entry with the current date and time.
- **View All Entries**: displays every saved entry with its timestamp.
- **Search for an Entry**: find entries by keyword or date (case-insensitive).
- **Delete All Entries**: clears the journal after a yes/no confirmation.
- **Exit**: closes the program.
- Handles invalid menu choices and a missing journal file gracefully.

## Concepts Used

- File handling in Python (`open()` with `"a"`, `"r"` and `"w"` modes)
- The `os` module (`os.path.exists`)
- The `datetime` module for timestamps
- Loops, conditionals and string methods (`split`, `strip`, `lower`)

## Requirements

- Python 3.x (no external libraries needed)

## How to Run

```bash
python pr6.py
```

## Menu

```
================================
     PERSONAL JOURNAL MANAGER
================================
1. Add a New Entry
2. View All Entries
3. Search for an Entry
4. Delete All Entries
5. Exit
================================
```

## Data Format

Entries are stored in `journal.txt`, one per line, in this format:

```
YYYY-MM-DD HH:MM:SS|your journal entry
```

## Screenshots

### Adding, viewing and searching an entry
![Add, view and search entry](screenshots/add_view_search.png)

### Deleting entries and handling invalid options
![Delete entries and invalid option](screenshots/delete_invalid.png)

### Invalid input and exiting the program
![Invalid option and exit](screenshots/invalid_exit.png)

> Place your screenshot images in a `screenshots/` folder next to this README using the file names above (or update the paths to match your files).

## Project Structure

```
.
├── pr6.py            # Main program
├── journal.txt       # Created automatically when the first entry is added
├── screenshots/      # Output screenshots
└── README.md
```

## Author

**Krish**

Under the guidance of **Girish Sir**
