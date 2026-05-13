# SafeFile Project

A Python context manager for safe file handling with flexible error logging.  
This mini‑project demonstrates resource safety, error handling, and clean project structure.

---

## Project Structure

safefile/
├── main/
│ └── safefile.py
├── tests/
│ └── test_safefile.py
├── venv/
├── .gitignore
├── requirements.txt
└── README.md

---

## Setup Instructions

1. **Clone the repository**
   git clone https://github.com/MkzCoding/safefile.git
   cd safefile
2. **Create a virtual environment**
   python -m venv venv
3. **Activate the environment**
   venv\Scripts\activate
4. **Intall dependencies**
   pip install -r requirements.txt

## Running Tests

Run all tests using:
python -m pytest -v

## Example Usage

from main.safefile import SafeFile

# Default error file (errors.txt)

try:
with SafeFile("data.txt", "r", log_to="file") as f:
content = f.read()
except Exception as e:
print("Caught exception outside:", e)

# Custom error file

try:
with SafeFile("data.txt", "r", log_to="file", error_file="notfound.log") as f:
content = f.read()
except Exception as e:
print("Caught exception outside:", e)

## Features

-Safe file open/close with context manager.
-Error logging to console or to a chosen file (error_file).
-Flexible design for extension (e.g., custom logging destinations).
-Unit tests with pytest.
