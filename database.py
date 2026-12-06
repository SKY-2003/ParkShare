
import sqlite3
from pathlib import Path

DATABASE_NAME = Path(__file__).parent / "parkshare.db"


def get_connection():
    connection = sqlite3.connect(DATABASE_NAME)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    return connection



def create_user_table():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            user_id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            role TEXT NOT NULL
        )
    """)

    connection.commit()
    connection.close()

    print("User table created successfully!")


def create_parking_table():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS parking_spaces (
            parking_id INTEGER PRIMARY KEY AUTOINCREMENT,
            provider_id INTEGER NOT NULL,
            location TEXT NOT NULL,
            vehicle_type TEXT NOT NULL,
            price REAL NOT NULL,
            description TEXT,
            FOREIGN KEY(provider_id) REFERENCES users(user_id)
        )
    """)

    connection.commit()
    connection.close()

    print("Parking spaces table created successfully!")


if __name__ == "__main__":
    create_user_table()
    create_parking_table()


def create_aviailability_table():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS availability (
        avilability_id INTEGER PRIMARY KEY AUTOINCREMENT,
        parking_id INTEGER NOT NULL,
        start_time TEXT NOT NULL,
        end_time TEXT NOT NULL,
        FOREIGN KEY (parking_id) REFERENCES parking_spaces(parking_id)
        )

    """)

    connection.commit()
    connection.close()

    print("Availability table create created successfully!")


if __name__ == "__main__":
    create_user_table()
    create_parking_table()
    create_aviailability_table()


def create_bookings_table():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS bookings (
            booking_id INTEGER PRIMARY KEY AUTOINCREMENT,
            customer_id INTEGER NOT NULL,
            parking_id INTEGER NOT NULL,
            booking_date TEXT NOT NULL,
            start_time TEXT NOT NULL,
            end_time TEXT NOT NULL,
            amount REAL NOT NULL,
            status TEXT DEFAULT 'Pending',

            FOREIGN KEY (customer_id)
                REFERENCES users(user_id),

            FOREIGN KEY (parking_id)
                REFERENCES parking_spaces(parking_id)
        )
    """)

    connection.commit()
    connection.close()

    print("Bookings table created successfully!")

if __name__ == "__main__":
    create_user_table()
    create_parking_table()
    create_aviailability_table()
    create_bookings_table()



# connection = get_connection()

# connection.execute("""
#     ALTER TABLE parking_spaces
#     ADD COLUMN location TEXT NOT NULL DEFAULT 'Unknown'
# """)

# connection.commit()
# connection.close()

# print("Location column added successfully!")