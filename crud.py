from database import (
    get_connection,
    create_user_table,
    create_parking_table,
    create_aviailability_table,
    create_bookings_table
)


def create_user(name, email, password_hash, role):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO users (name, email, password, role)
        VALUES (?, ?, ?, ?)
    """, (name, email, password_hash, role))

    connection.commit()

    user_id = cursor.lastrowid

    connection.close()

    print("User added successfully!")

    return user_id



# if __name__=="__main__":
#     create_user(
#         "Mahi",
#         "mahi@gmail.com",
#         "demo_hash_for_testing_only",
#         "customer"

#     )


def read_users():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT user_id, name, email, role
        FROM users
    """)

    users = cursor.fetchall()

    connection.close()

    for user in users:
        print(dict(user))


# if __name__=="__main__":
#     read_users()


def update_user(email, new_name):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        UPDATE users
        SET name = ?
        WHERE email = ?
    """, (new_name, email))

    connection.commit()
    if cursor.rowcount > 0:
        print("User updated successfully!")
    else:
        print("User not found!")

    connection.close()

# if __name__=="__main__":
#     update_user("mahi@gmail.com", "mahi yadav")
#     read_users()


def delete_user(email):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
       DELETE FROM users WHERE email = ?
    """, (email,))
    connection.commit()

    if cursor.rowcount > 0:
        print("User deleted successfully!")
    else:
        print("User not found!")

    connection.close()

# if __name__=="__main__":
#     delete_user("mahi@gmail.com")
#     read_users()

def create_parking(provider_id, location, vehicle_type, price, description):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO parking_spaces
        (provider_id, location, vehicle_type, price, description)
        VALUES (?, ?, ?, ?, ?)
    """, (provider_id, location, vehicle_type, price, description))

    connection.commit()
    connection.close()

    print("Parking space added successfully!")


# if __name__ == "__main__":
#     create_parking(
#         2,
#         "Madhapur, Hyderabad",
#         "Car",
#         50,
#         "Covered parking space"
#     )




def read_parking_spaces():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM parking_spaces")
    parking_spaces = [dict(parking) for parking in cursor.fetchall()]

    connection.close()

    return parking_spaces

def read_parking_by_id(parking_id):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "SELECT * FROM parking_spaces WHERE parking_id = ?",
        (parking_id,)
    )

    parking = cursor.fetchone()
    connection.close()

    return dict(parking) if parking else None


# if __name__ == "__main__":
#     read_parking_space()


def update_parking(parking_id, location, vehicle_type, price, description):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        UPDATE parking_spaces
        SET location = ?,
            vehicle_type = ?,
            price = ?,
            description = ?
        WHERE parking_id = ?
    """, (location, vehicle_type, price, description, parking_id))

    connection.commit()

    if cursor.rowcount > 0:
        print("Parking space updated successfully!")
    else:
        print("Parking space not found!")

    connection.close()
# if __name__ == "__main__":
#     update_parking(
#         1,
#         "Gachibowli, Hyderabad",
#         "Car",
#         80,
#         "Covered parking with security"
#     )

def delete_parking(parking_id):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM parking_spaces WHERE parking_id = ?",
        (parking_id,)
    )

    deleted_rows = cursor.rowcount
    connection.commit()
    connection.close()

    if deleted_rows > 0:
        print(f"Parking ID {parking_id} deleted successfully!")
        return True
    else:
        print(f"Parking ID {parking_id} not found!")
        return False

# if __name__ == "__main__":
#     create_user(
#         "parkshare provider",
#         "provider1@gmail.com",
#         "demo_hash_for_testing_only",
#         "provider"
#     )


def search_parking_by_location(location):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT * FROM parking_spaces
        WHERE location LIKE ?
        """,
        ('%' + location + '%',)
    )

    parking_spaces = [
        dict(parking) for parking in cursor.fetchall()
    ]

    connection.close()

    return parking_spaces

def filter_parking(location="", vehicle_type=""):
    connection = get_connection()
    cursor = connection.cursor()

    query = "SELECT * FROM parking_spaces WHERE 1=1"
    values = []

    if location:
        query += " AND location LIKE ?"
        values.append('%' + location + '%')

    if vehicle_type:
        query += " AND vehicle_type = ?"
        values.append(vehicle_type)

    cursor.execute(query, values)

    parking_spaces = [
        dict(parking) for parking in cursor.fetchall()
    ]

    connection.close()

    return parking_spaces



def create_booking(customer_id, parking_id, booking_date, start_time, end_time, amount):
    connection = get_connection()
    cursor = connection.cursor()

   
    cursor.execute(
        """
        SELECT booking_id
        FROM bookings
        WHERE parking_id = ?
        AND booking_date = ?
        AND status IN ('Pending', 'Accepted')
        AND start_time < ?
        AND end_time > ?
        """,
        (parking_id, booking_date, end_time, start_time)
    )

    existing_booking = cursor.fetchone()

    if existing_booking:
        connection.close()
        return None

    # Create a new booking if no time conflict exists
    cursor.execute(
        """
        INSERT INTO bookings
        (customer_id, parking_id, booking_date, start_time, end_time, amount, status)
        VALUES (?, ?, ?, ?, ?, ?, ?)
        """,
        (customer_id, parking_id, booking_date, start_time, end_time, amount, "Pending")
    )

    connection.commit()
    booking_id = cursor.lastrowid
    connection.close()

    return booking_id


def read_customer_bookings(customer_id):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT
            bookings.*,
            parking_spaces.location,
            parking_spaces.vehicle_type
        FROM bookings
        JOIN parking_spaces
        ON bookings.parking_id = parking_spaces.parking_id
        WHERE bookings.customer_id = ?
        ORDER BY bookings.booking_id DESC
        """,
        (customer_id,)
    )

    bookings = [dict(booking) for booking in cursor.fetchall()]

    connection.close()

    return bookings


def cancel_booking(booking_id, customer_id):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        """
        UPDATE bookings
        SET status = 'Cancelled'
        WHERE booking_id = ?
        AND customer_id = ?
        AND status = 'Pending'
        """,
        (booking_id, customer_id)
    )

    connection.commit()
    updated = cursor.rowcount
    connection.close()

    return updated



def read_provider_bookings(provider_id):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT
            bookings.*,
            parking_spaces.location,
            parking_spaces.vehicle_type,
            users.name AS customer_name,
            users.email AS customer_email
        FROM bookings
        JOIN parking_spaces
            ON bookings.parking_id = parking_spaces.parking_id
        JOIN users
            ON bookings.customer_id = users.user_id
        WHERE parking_spaces.provider_id = ?
        ORDER BY bookings.booking_id DESC
        """,
        (provider_id,)
    )

    bookings = [dict(booking) for booking in cursor.fetchall()]

    connection.close()

    return bookings

def update_booking_status(booking_id, provider_id, new_status):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        """
        UPDATE bookings
        SET status = ?
        WHERE booking_id = ?
        AND parking_id IN (
            SELECT parking_id
            FROM parking_spaces
            WHERE provider_id = ?
        )
        AND status = 'Pending'
        """,
        (new_status, booking_id, provider_id)
    )

    connection.commit()
    updated = cursor.rowcount
    connection.close()

    return updated
