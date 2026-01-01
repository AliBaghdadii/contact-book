# Contact Book Application

A simple Python-based contact management system with a command-line interface for storing and managing contact information.

## Features

- **Add Contacts**: Store contacts with name, phone number, and email address
- **View Contacts**: Display all contacts in a nicely formatted table
- **Update Contacts**: Edit existing contact information with optional field clearing
- **Delete Contacts**: Remove contacts from the address book
- **User-friendly CLI**: Interactive menu-driven interface

## Installation

### Prerequisites
- Python 3.x
- `tabulate` library

### Setup
1. Clone or download the repository
2. Install the required dependency:
   ```bash
   pip install tabulate
   ```

## Usage

Run the application:
```bash
python contact_book.py
```

### Menu Options
1. **Add Contact**: Create a new contact entry
2. **Edit Contact**: Modify existing contact information
   - Press Enter to keep current value
   - Enter `-` to clear the field
3. **View Contacts**: Display all saved contacts
4. **Delete Contact**: Remove a contact by name
5. **Exit**: Close the application

## Code Structure

### Main Components

#### `ContactBook` Class
- **`__init__(self)`**: Initializes an empty contact dictionary
- **`add_contact(name, phone, email)`**: Adds a new contact with validation
- **`view_contacts()`**: Displays all contacts in table format
- **`delete_contact(name)`**: Removes a contact by name
- **`update_contact(name, phone, email)`**: Updates contact fields with sentinel value handling

#### Key Features
- Uses `defaultdict` for efficient contact storage
- `SENTINEL` object for distinguishing between "no update" and "clear field"
- Formatted table output using `tabulate` library
- Input validation and error handling

## Example Usage

```
1. Add Contact
2. Edit Contact
3. View Contacts
4. Delete Contact
5. Exit

Please enter your option: 1

Enter contact name: John Doe
Enter contact phone: 555-0123
Enter contact email: john@example.com

Contact added successfully!
```

## Dependencies

- **Python Standard Library**:
  - `collections.defaultdict`
- **Third-party**:
  - `tabulate`: For creating formatted tables (install via `pip install tabulate`)

## Error Handling

- Prevents duplicate contact entries
- Handles missing contacts during update/delete operations
- Validates user input with clear error messages
- Gracefully handles empty contact lists

## Limitations & Future Enhancements

### Current Limitations
- Data is not persisted between sessions
- No input validation for phone/email formats
- Single-user only, no multi-user support

### Possible Enhancements
- Add data persistence (JSON/CSV/SQLite)
- Implement contact search functionality
- Add contact categories/groups
- Export/import contacts
- Add phone/email format validation
- Implement backup/restore functionality

## License

This project is provided as-is for educational purposes. Feel free to modify and extend it according to your needs.

## Contributing

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Create a Pull Request

## Author

Created as a demonstration of Python CLI application development with object-oriented programming principles.