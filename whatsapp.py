import json
import os
from tkinter import *
from tkinter import messagebox
import pythoncom
import win32com.client

# Contacts are stored in contacts.json by default.
# MySQL is also supported (not in use now): set the environment variable
# JARVIS_USE_MYSQL=1 (and JARVIS_DB_PASSWORD). See README for the table.
USE_MYSQL = os.getenv('JARVIS_USE_MYSQL') == '1'
CONTACTS_FILE = 'contacts.json'

phone = None


def speak(audio):
    pythoncom.CoInitialize()
    win32com.client.Dispatch("SAPI.SpVoice").Speak(audio)


def connect():
    import mysql.connector as s
    return s.connect(host='localhost', user='root',
                     passwd=os.getenv('JARVIS_DB_PASSWORD', ''), database='jarvis')


def read_file():
    if not os.path.exists(CONTACTS_FILE):
        return {}
    with open(CONTACTS_FILE, encoding='utf-8') as f:
        return json.load(f)


def find_number(name):
    if not USE_MYSQL:
        return read_file().get(name)
    con = connect()
    cur = con.cursor()
    cur.execute('select Phone_no from whatsapp where Name=%s', (name,))
    row = cur.fetchone()
    con.close()
    return row[0] if row else None


def add_contact(name, number):
    if not USE_MYSQL:
        contacts = read_file()
        contacts[name] = number
        with open(CONTACTS_FILE, 'w', encoding='utf-8') as f:
            json.dump(contacts, f, indent=2)
        return
    con = connect()
    con.cursor().execute('insert into whatsapp values(%s, %s)', (number, name))
    con.commit()
    con.close()


def save_data():
    global phone
    number = e1.get().strip()
    name = e2.get().strip().lower()
    if not number or not name:
        messagebox.showinfo("", "Blank not allowed")
    elif not number.isdigit():
        messagebox.showinfo("", "Please enter a valid phone number")
    elif find_number(name) is not None:
        messagebox.showinfo("", "The name already exists")
    else:
        phone = int(number)
        add_contact(name, phone)
        messagebox.showinfo("", "Data added successfully")
        root.destroy()


def data_check(name):
    global phone
    phone = None
    number = find_number(name)
    if number is not None:
        return number
    speak('No record found')
    load_gui()
    return phone


def load_gui():
    global  e1, e2, root
    root = Tk()
    root.title('LOGIN')
    root.geometry("300x200")
    Label(root, text="PHONE NUMBER").place(x=10, y=10)
    Label(root, text="NAME").place(x=10, y=40)

    e1 = Entry(root)
    e1.place(x=140, y=10)

    e2 = Entry(root)
    e2.place(x=140, y=40)

    global button
    Button(root, text='Submit', command=save_data, height=3, width=13).place(x=10, y=100)
    # Thread(target=palcy).start()
    root.mainloop()


if __name__ == "__main__":
    print(data_check(input("Name: ").lower()))