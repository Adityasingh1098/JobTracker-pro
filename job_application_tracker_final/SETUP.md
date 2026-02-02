🔧 Prerequisites

Make sure you have installed:

Python 3.8+

MySQL Server

Git

Internet connection (for OTP emails)

🖥️ Step 1: Clone Repository
git clone https://github.com/yourusername/job-tracker.git
cd job-tracker

📦 Step 2: Install Required Packages
pip install mysql-connector-python

🗄️ Step 3: Create Database
Login to MySQL:
CREATE DATABASE jobtracker;
USE jobtracker;

Create tables:
CREATE TABLE record (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    dob VARCHAR(50),
    emailid VARCHAR(100) UNIQUE
);

CREATE TABLE appliedrecord (
    id INT AUTO_INCREMENT PRIMARY KEY,
    date VARCHAR(50),
    company VARCHAR(100),
    position VARCHAR(100),
    feedback TEXT,
    notes TEXT,
    result VARCHAR(50),
    status VARCHAR(50)
);

CREATE TABLE schedulerecord (
    id INT AUTO_INCREMENT PRIMARY KEY,
    remindertime DATETIME,
    sched VARCHAR(200),
    notes TEXT
);

CREATE TABLE resumes (
    id INT,
    resume_name VARCHAR(100),
    file_path VARCHAR(255)
);

🔐 Step 4: Configure Environment Variables
Windows (PowerShell)

setx DB_PASSWORD "your_mysql_password"
setx EMAIL_ADDRESS "your_email@gmail.com"
setx EMAIL_PASSWORD "your_app_password"

Linux / Mac
export DB_PASSWORD="your_mysql_password"
export EMAIL_ADDRESS="your_email@gmail.com"
export EMAIL_PASSWORD="your_app_password"

▶️ Step 5: Run Project


📩 Email Setup

Enable 2-Step Verification in Gmail

Create App Password

Use that password in EMAIL_PASSWORD
