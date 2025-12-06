import mysql.connector

import os
from dotenv import load_dotenv
load_dotenv()

# db connection
# add the data
# fetch the data
# update the data

def get_db_connection():
    try:
        conn = mysql.connector.connect(
            host="localhost",
            user=os.getenv("MYSQL_USER"),
            password= os.getenv("MYSQL_PASSWORD"),
            database="hotel_db_3"
        )
        return conn
    except mysql.connector.Error as err:
        print(f"Error connecting to MySQL: {err}")
        return None

def initialize_database():
    conn= get_db_connection()
    if conn:
        c= conn.cursor()
        #HOTEL TABLE
        c.execute('''
            CREATE TABLE IF NOT EXISTS hotels(
                id INT AUTO_INCREMENT PRIMARY KEY,
                room_type VARCHAR(255) NOT NULL,
                price INT NOT NULL,
                availability INT NOT NULL    
            )
        ''')

        #BOOKING TABLE
        c.execute('''
            CREATE TABLE IF NOT EXISTS bookings(
                id INT AUTO_INCREMENT PRIMARY KEY,
                user_name VARCHAR(255) NOT NULL,
                room_type VARCHAR(255) NOT NULL,
                num_rooms INT NOT NULL,
                check_in_date DATE NOT NULL,
                check_out_date DATE NOT NULL 
            )
        ''')
        conn.commit()
        conn.close()


def add_hotel_info(room_type, price, availability):
    conn= get_db_connection()
    if conn:
        c= conn.cursor()
        c.execute("INSERT INTO hotels (room_type, price, availability) VALUES(%s, %s, %s)", (room_type, price, availability))    
        conn.commit()
        conn.close()


def get_all_hotel_info():
    conn= get_db_connection()
    if conn:
        c= conn.cursor()
        c.execute("SELECT room_type, price, availability FROM hotels")
        hotels= c.fetchall()
        conn.close()
        return hotels
    return []

def get_hotel_info(room_type):
    conn= get_db_connection()
    if conn:
        c= conn.cursor()
        c.execute('''
            SELECT room_type, price, availability FROM hotels WHERE room_type=%s
        ''', (room_type))
        hotel= c.fetchone()
        conn.close()
        return hotel
    return None

def book_room(user_name, room_type, num_rooms, check_in_date, check_out_date):
    conn= get_db_connection()
    if conn:
        c= conn.cursor()
        try:
            c.execute("UPDATE hotels SET availability= availability - %s WHERE room_type= %s", (num_rooms, room_type))
            c.execute("INSERT INTO BOOKINGS (user_name, room_type, num_rooms, check_in_date, check_out_date) VALUES (%s, %s, %s, %s, %s)", 
                      (user_name, room_type, num_rooms, check_in_date, check_out_date))
            conn.commit()
            return True
        except mysql.connector.Error as err:
            print(f"Error booking room: {err}")
            conn.rollback()
            return False
        finally:
            conn.close()
    return False

def get_all_bookings():
    conn= get_db_connection()
    if conn:
        c= conn.cursor()
        c.execute("SELECT user_name, room_type, num_rooms, check_in_date, check_out_date FROM bookings")
        bookings= c.fetchall()
        conn.close()
        return bookings
    return []

if __name__=='__main__':
    initialize_database()
    # print("Available rooms:", get_all_hotel_info())
    add_hotel_info('Deluxe', 4000, 10)
    add_hotel_info('Standard', 2500, 20)
    add_hotel_info('Suite', 7000, 5)

