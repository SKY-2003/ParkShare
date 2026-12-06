# ParkShare – Parking Space Booking System

ParkShare is a web-based parking space booking application built using Python and FastAPI.

It helps customers find available parking spaces, book parking slots, and manage their bookings. Parking providers can add parking spaces and manage customer booking requests.

## Technologies Used

- Python
- FastAPI
- SQLite
- HTML
- CSS
- Jinja2
- SQL

## Features

### Customer
- View available parking spaces
- Search parking by location
- Filter parking by vehicle type
- View parking space details
- Book parking slots by date and time
- View booking history
- Cancel pending bookings
- Check booking status

### Parking Provider
- Add parking spaces
- View booking requests
- Accept booking requests
- Reject booking requests
- View customer and booking details

### Booking Management
- Automatic booking amount calculation
- Booking status management
- Prevention of overlapping bookings

## Project Structure

```text
ParkShare/
│
├── main.py
├── crud.py
├── database.py
├── requirements.txt
├── README.md
│
├── templates/
│   ├── index.html
│   ├── parking.html
│   ├── parking_detail.html
│   ├── booking.html
│   ├── my_booking.html
│   ├── provider.html
│   └── provider_dashboard.html
│
└── static/
    └── static.css
```

## Installation and Setup

1. Clone the repository:

```bash
git clone https://github.com/SKY-2003/ParkShare.git
```

2. Open the project folder:

```bash
cd ParkShare
```

3. Create a virtual environment:

```bash
python -m venv venv
```

4. Activate the virtual environment on Windows:

```bash
venv\Scripts\activate
```

5. Install dependencies:

```bash
pip install -r requirements.txt
```

6. Start the application:

```bash
python -m uvicorn main:app --reload
```

7. Open in your browser:

```text
http://127.0.0.1:8000
```

## Future Improvements

- User authentication and role-based access
- Online payment integration
- Improved parking availability management

## Author

Developed as a B.Tech project to practise Python, FastAPI, database operations, and web development.