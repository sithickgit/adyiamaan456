# Bus Reservation System

A simple Flask web application for bus reservations with MySQL database.

## Features

- User-friendly HTML form with 8 input fields
- Data storage in MySQL database
- Flask backend for handling requests

## Setup

1. Install Python 3.x if not already installed.

2. Install MySQL and create a database named `bus_reservation`.

3. Update the database credentials in `app.py`:
   - `MYSQL_USER`: Your MySQL username (default: 'root')
   - `MYSQL_PASSWORD`: Your MySQL password

4. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

5. Run the application:
   ```
   python app.py
   ```

6. Open your browser and go to `http://127.0.0.1:5000/`

## Database Schema

The application creates a `reservations` table with the following columns:
- id (INT, AUTO_INCREMENT, PRIMARY KEY)
- name (VARCHAR(100))
- email (VARCHAR(100))
- phone (VARCHAR(20))
- departure (VARCHAR(100))
- destination (VARCHAR(100))
- date (DATE)
- time (TIME)
- seats (INT)

## Troubleshooting

- **MySQL connection error**: Ensure MySQL is running and credentials are correct.
- **Database not found**: Create the `bus_reservation` database in MySQL.
- **Port 5000 in use**: Change the port in `app.run(debug=True, port=5001)` if needed.
- **Import errors**: Make sure all dependencies are installed.

## Input Fields

The form collects the following information:
1. Full Name
2. Email
3. Phone Number
4. Departure City
5. Destination City
6. Travel Date
7. Travel Time
8. Number of Seats