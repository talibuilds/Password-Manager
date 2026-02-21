# Password Manager

A desktop Password Manager application built with Python and Tkinter. It allows users to generate strong, random passwords, store credentials locally in a structured JSON file, search for saved credentials, and copy passwords to the clipboard instantly.

---

## Features

- **Password Generator**: Generates a strong random password consisting of uppercase and lowercase letters, numbers, and special symbols. The generated password is automatically inserted into the password field and copied to the clipboard.
- **Clipboard Integration**: The generated password is instantly copied to the system clipboard using `pyperclip`, so it can be pasted anywhere without manual selection.
- **Save Credentials**: Saves the website name, username/email, and password to a local JSON file (`data.json`) in a structured, readable format.
- **Search Credentials**: Enter a website name and click **Search** to instantly retrieve the saved username and password for that site. Displays an error if no record is found.
- **Input Validation**: Validates that all three fields (website, username, and password) are not empty before saving. Displays an error message if any field is blank.
- **Save Confirmation Dialog**: Before saving, the application prompts the user with a confirmation dialog showing the entered credentials, giving the user a chance to review before committing.
- **Pre-filled Username**: The username/email field is pre-filled with a default email address for convenience.
- **Non-resizable Window**: The application window is fixed in size to maintain a consistent and clean layout.
- **Custom Logo**: Displays a custom logo image (`logo.png`) at the top of the window for a polished look.

---

## Project Structure

```
Password Manager/
|-- main.py          # Main application script
|-- logo.png         # Logo image displayed in the UI
|-- data.json        # JSON file where credentials are saved (auto-created on first save)
|-- README.md        # Project documentation
```

---

## Requirements

- Python 3.x
- `tkinter` (built-in with Python)
- `pyperclip`

Install the required third-party library using pip:

```bash
pip install pyperclip
```

---


## How to Use

1. **Website**: Enter the name of the website or service for which you are saving the password.
2. **Username/Email**: Enter your username or email address. A default email is pre-filled for convenience.
3. **Password**:
   - Type a password manually, or
   - Click **Generate Password** to auto-generate a strong random password. The generated password will appear in the field and be copied to your clipboard automatically.
4. Click **Add** to save the credentials. A confirmation dialog will appear showing the details before saving.
5. After saving, the website and password fields are cleared automatically, ready for the next entry.
6. **Search**: Enter a website name and click the **Search** button to retrieve the saved username and password for that site.

---

## Data Storage

Credentials are stored in a JSON file named `data.json` in the same directory as the application. Each entry uses the website name as the key, with the username and password stored as nested fields:

```json
{
    "example.com": {
        "Username": "user@example.com",
        "Password": "Abc123!xyz"
    }
}
```

If `data.json` does not exist when the first entry is saved, it is created automatically. Subsequent entries are merged into the existing file without overwriting previous records.

---

## Password Generation Details

The password generator creates a randomized password using the following character pools:

| Character Type       | Count (Random Range) |
|----------------------|----------------------|
| Letters (a-z, A-Z)   | 8 to 10              |
| Numbers (0-9)        | 2 to 4               |
| Symbols (!#$%&()*+)  | 2 to 4               |

The characters are then shuffled to produce an unpredictable password of 12 to 18 characters in length.

---

## Author

Developed by **TALIB**
