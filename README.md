# Password Manager

> Secure. Simple. Fast. — A Tkinter-based desktop app to generate, save, and search passwords locally.

---

## Features

| Feature | Description |
|---|---|
| Password Generator | Generates a 12-18 char random password (letters + numbers + symbols) & auto-copies to clipboard |
| Search | Look up any saved credential instantly by website name |
| JSON Storage | Credentials saved in structured `data.json` — no overwriting, new entries are merged |
| Clipboard | Password auto-copied via `pyperclip` on generation |
| Validation | Blocks saving if any field is empty |
| Confirmation | Review credentials in a dialog before saving |

---

## Stack

- **Language**: Python 3.x
- **GUI**: Tkinter (built-in)
- **Clipboard**: `pyperclip` — `pip install pyperclip`

---

## Usage

1. Enter **Website**, **Username**, and **Password** (or hit **Generate Password**)
2. Click **Search** to retrieve a saved credential by website name
3. Click **Add** → confirm the dialog → saved to `data.json`

---

## Data Format

```json
{
    "example.com": {
        "Username": "user@example.com",
        "Password": "Abc123!xyz"
    }
}
```

---

## Password Generator Logic

| Type | Count |
|---|---|
| Letters | 8 – 10 |
| Numbers | 2 – 4 |
| Symbols | 2 – 4 |

> Total: 12 – 18 characters, fully shuffled.

---

## Project Structure

```
Password Manager/
├── main.py       # App logic
├── logo.png      # UI logo
├── data.json     # Credential store (auto-created)
└── README.md
```

---

Developed by **TALIB**
