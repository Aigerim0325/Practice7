import csv
from connect import get_connection

def create_table():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS phonebook(
            id SERIAL PRIMARY KEY,
            username VARCHAR(100) UNIQUE,
            phone VARCHAR(20)
        )
    """)

    conn.commit()
    cur.close()
    conn.close()

def insert_from_csv():
    conn = get_connection()
    cur = conn.cursor()

    with open("contacts.csv") as f:
        reader = csv.DictReader(f)
        for row in reader:
            cur.execute(
                "INSERT INTO phonebook(username, phone) VALUES (%s,%s) ON CONFLICT DO NOTHING",
                (row["username"], row["phone"])
            )

    conn.commit()
    cur.close()
    conn.close()
    print("CSV inserted")

def insert_console():
    name = input("Name: ")
    phone = input("Phone: ")

    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        "INSERT INTO phonebook(username, phone) VALUES (%s,%s)",
        (name, phone)
    )

    conn.commit()
    cur.close()
    conn.close()

def update_contact():
    name = input("Who to update: ")
    new_phone = input("New phone: ")

    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        "UPDATE phonebook SET phone=%s WHERE username=%s",
        (new_phone, name)
    )

    conn.commit()
    cur.close()
    conn.close()

def query_contacts():
    prefix = input("Phone prefix: ")

    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        "SELECT * FROM phonebook WHERE phone LIKE %s",
        (prefix + "%",)
    )

    for row in cur.fetchall():
        print(row)

    cur.close()
    conn.close()

def delete_contact():
    name = input("Delete name: ")

    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        "DELETE FROM phonebook WHERE username=%s",
        (name,)
    )

    conn.commit()
    cur.close()
    conn.close()

create_table()

while True:
    print("\n1 CSV insert")
    print("2 Add contact")
    print("3 Update")
    print("4 Query")
    print("5 Delete")
    print("0 Exit")

    ch = input()

    if ch == "1":
        insert_from_csv()
    elif ch == "2":
        insert_console()
    elif ch == "3":
        update_contact()
    elif ch == "4":
        query_contacts()
    elif ch == "5":
        delete_contact()
    elif ch == "0":
        break