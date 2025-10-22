# Customer Management System

A Flask-based CRUD application for managing customer information with Bootstrap styling.

## Features

- Create, Read, Update, and Delete customer records
- Tabbed form interface for better organization
- Bootstrap styling for a modern look
- SQLite database for data storage
- Sample data included

## Setup

1. Create and activate the virtual environment:
```bash
python3 -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

2. Install the required packages:
```bash
pip install -r requirements.txt
```

3. Initialize the database and add sample data:
```bash
python add_sample_data.py
```

4. Run the application:
```bash
python app.py
```

5. Open your web browser and navigate to `http://localhost:5000`

## Project Structure

- `app.py`: Main application file with routes and database models
- `templates/`: HTML templates
  - `base.html`: Base template with common elements
  - `index.html`: Customer list view
  - `add.html`: Form for adding new customers
  - `edit.html`: Form for editing existing customers
- `add_sample_data.py`: Script to populate the database with sample data
- `requirements.txt`: Python package dependencies

## Database Schema

The application uses SQLite with the following main table:

### Customer
- Basic Information (name, gender, ID, etc.)
- Loan Information (loan ID, contract details, etc.)
- Payment Information (account numbers, payment dates, etc.)

## Usage

1. View all customers on the home page
2. Click "Add New Customer" to create a new record
3. Use the tabbed interface to enter information in different categories
4. Edit or delete existing records using the action buttons
5. All changes are automatically saved to the SQLite database 