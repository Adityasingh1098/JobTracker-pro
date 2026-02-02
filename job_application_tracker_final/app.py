import random
import smtplib
import time
import mysql.connector
from tkinter import filedialog
import tkinter as tk
from tkinter import messagebox
from datetime import datetime
import shutil
import os
import uuid


# ================== CONFIG ==================

DB_HOST = "localhost"
DB_USER = "root"
DB_PASSWORD = os.getenv("DB_PASSWORD")   # Set in system env
DB_NAME = "jobtracker"
DB_PORT = 3307

EMAIL_ADDRESS = os.getenv("EMAIL_ADDRESS")   # Set in system env
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")

# ============================================


def get_db_connection():
    return mysql.connector.connect(
        host=DB_HOST,
        user=DB_USER,
        password=DB_PASSWORD,
        database=DB_NAME,
        port=DB_PORT
    )


def startingintro():
    print("Hello welcome to the job tracker")
    time.sleep(3)

    print("so whats on your mind?")
    time.sleep(1)

    print("are you a existing user so wanna login or wanna jump to register page")
    time.sleep(3)

    print("press 1 for login and press 2 for registration process")

    user_input01 = eval(input())

    if user_input01 == 2:
        print("horray new user")
        time.sleep(2)
        print("starting the registration process...")
        registeration()

    elif user_input01 == 1:
        print("welcome back sir")
        login()

    else:
        print("wrong input")


# ================= REGISTRATION =================


def registeration():

    user_input02 = input("enter your name: ")
    user_input03 = input("enter your date of birth: ")
    user_input04 = input("enter your email id: ")

    print("Let's verify your email id")

    otp = random.randint(1000, 9999)

    sendingemail(otp, user_input04)

    print("OTP has been sent on your email")

    user_input05 = eval(input("enter OTP: "))

    if otp == user_input05:

        insertrecord(user_input02, user_input03, user_input04)

        print("OTP verified successfully")

        time.sleep(3)

        startingintro()

    else:
        print("OTP verification failed")
        startingintro()


# ================= LOGIN =================


def login():

    user_input06 = input("enter your email id: ")

    result = verification(user_input06)

    if result:

        otp = random.randint(1000, 9999)

        sendingemail(otp, user_input06)

        user_entered_otp = eval(input("enter OTP: "))

        if user_entered_otp == otp:

            print("Login successful")
            options()

        else:
            print("Wrong OTP")
            login()

    else:

        print("Email not registered")
        startingintro()


# ================= MENU =================


def options():

    print("""
1) New Entry
2) Check Records
3) Set Schedule
4) View Schedules
5) Update Status
6) Upload Resume
7) Download Resume
""")

    user_input07 = eval(input("Enter option: "))

    if user_input07 == 1:
        newentery()

    elif user_input07 == 2:
        checkrecord()

    elif user_input07 == 3:
        setschedule()

    elif user_input07 == 4:
        scheduledisplay()

    elif user_input07 == 5:
        statusset()

    elif user_input07 == 6:
        a = input("User ID: ")
        b = input("Resume Name: ")
        upload_resume(a, b)

    elif user_input07 == 7:
        a = input("Resume ID: ")
        download_resume(a)

    else:
        print("Wrong input")


# ================= RESUME =================


def choose_the_file():

    root = tk.Tk()
    root.withdraw()

    file_path = filedialog.askopenfilename(
        title="Select Resume",
        filetypes=[("PDF Files", "*.pdf")]
    )

    return file_path


def upload_resume(user_id, resume_name):

    file_path = choose_the_file()

    if not file_path:
        print("No file selected")
        return

    folder = "resumes"
    os.makedirs(folder, exist_ok=True)

    filename = str(uuid.uuid4()) + "_" + os.path.basename(file_path)

    new_path = os.path.join(folder, filename)

    shutil.copy(file_path, new_path)

    con = get_db_connection()
    cur = con.cursor()

    sql = """
    INSERT INTO resumes (id, resume_name, file_path)
    VALUES (%s, %s, %s)
    """

    cur.execute(sql, (user_id, resume_name, new_path))

    con.commit()

    cur.close()
    con.close()

    print("Resume uploaded successfully")

    options()


def download_resume(resume_id):

    con = get_db_connection()
    cur = con.cursor()

    cur.execute(
        "SELECT file_path FROM resumes WHERE id = %s",
        (resume_id,)
    )

    path = cur.fetchone()[0]

    save_to = filedialog.asksaveasfilename(
        defaultextension=".pdf"
    )

    if save_to:
        shutil.copy(path, save_to)

        print("Downloaded successfully")

    cur.close()
    con.close()


# ================= DATABASE =================


def newentery():

    con = get_db_connection()
    cur = con.cursor()

    date = input("Date: ")
    company = input("Company: ")
    position = input("Position: ")
    feedback = input("Feedback: ")
    notes = input("Notes: ")
    result = input("Result: ")

    sql = """
    INSERT INTO appliedrecord
    (date,company,position,feedback,notes,result)
    VALUES (%s,%s,%s,%s,%s,%s)
    """

    cur.execute(sql, (date, company, position, feedback, notes, result))

    con.commit()

    cur.close()
    con.close()

    print("Data saved")

    options()


def checkrecord():

    con = get_db_connection()
    cur = con.cursor()

    cur.execute("SELECT company FROM appliedrecord")

    records = cur.fetchall()

    for i in records:
        print(i)

    cur.close()
    con.close()

    options()


def statusset():

    con = get_db_connection()
    cur = con.cursor()

    companyname = input("Company: ")
    status = input("Status: ")

    sql = "UPDATE appliedrecord SET status=%s WHERE company=%s"

    cur.execute(sql, (status, companyname))

    con.commit()

    cur.close()
    con.close()

    print("Status updated")

    options()


def setschedule():

    con = get_db_connection()
    cur = con.cursor()

    date_time_input = input("YYYY-MM-DD HH:MM: ")

    try:
        remindertime = datetime.strptime(date_time_input, "%Y-%m-%d %H:%M")
    except:
        print("Wrong format")
        return

    sched = input("Schedule: ")
    notes = input("Notes: ")

    sql = """
    INSERT INTO schedulerecord
    (remindertime,sched,notes)
    VALUES (%s,%s,%s)
    """

    cur.execute(sql, (remindertime, sched, notes))

    con.commit()

    cur.close()
    con.close()

    print("Schedule saved")

    options()


def scheduledisplay():

    con = get_db_connection()
    cur = con.cursor()

    cur.execute("SELECT * FROM schedulerecord")

    output = cur.fetchall()

    for i in output:
        print(i)

    cur.close()
    con.close()

    options()


# ================= EMAIL =================


def sendingemail(a, useremail):

    if not EMAIL_ADDRESS or not EMAIL_PASSWORD:
        print("Email not configured")
        return

    message = f"""
Your OTP is {a}

Do not share with anyone.
"""

    server = smtplib.SMTP("smtp.gmail.com", 587)

    server.starttls()

    server.login(EMAIL_ADDRESS, EMAIL_PASSWORD)

    server.sendmail(
        EMAIL_ADDRESS,
        useremail,
        message
    )

    server.quit()


# ================= USERS =================


def insertrecord(name, dob, emailid):

    con = get_db_connection()
    cur = con.cursor()

    sql = "INSERT INTO record(name,dob,emailid) VALUES(%s,%s,%s)"

    cur.execute(sql, (name, dob, emailid))

    con.commit()

    cur.close()
    con.close()


def verification(emailid):

    con = get_db_connection()
    cur = con.cursor()

    try:

        sql = "INSERT INTO record(emailid) VALUES(%s)"

        cur.execute(sql, (emailid,))

        con.commit()

        return False

    except:

        return True

    finally:

        cur.close()
        con.close()


# ================= START =================

startingintro()
