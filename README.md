# ✈️ QR Code-Based Aircraft Engine Component Tracking and Maintenance Management System
A web-based Aircraft Engine Component Tracking and Maintenance Management System developed using **Python, Flask, MySQL, HTML, CSS, and QR Code technology**.
This project was developed as an internship project to demonstrate how QR codes can simplify aircraft engine component tracking, maintenance management, and digital record keeping.

# 📌 Project Overview
Aircraft maintenance involves tracking thousands of engine components. Managing these records manually is time-consuming and prone to errors.
This project provides a digital solution where every aircraft engine component is assigned a unique QR code. Engineers and technicians can easily search component information, update maintenance records, and manage service schedules through a centralized web application.

# 🎯 Objectives
- Digitize aircraft engine component records
- Generate QR codes for every component
- Reduce manual paperwork
- Track maintenance status
- Manage service schedules
- Enable quick component searching
- Provide secure role-based login

# 🚀 Features
- Secure Login System
- Role-Based Login
- Add New Components
- View All Components
- Search by Component ID
- Search by Engine Number
- Update Maintenance Details
- Delete Components
- Automatic QR Code Generation
- QR Code Download
- Maintenance Status Tracking
- Professional HAL-Themed User Interface

# 🛠 Technologies Used
- Python
- Flask
- MySQL
- HTML5
- CSS3
- QRCode Python Library
- VS Code

# 📂 Project Structure
HAL_QR_Project/

│── app.py
│── database.py
│── requirements.txt

│── static/
│     ├── style.css
│     ├── hal_logo.png
│     └── qr_codes/

│── templates/
│     ├── login.html
│     ├── dashboard.html
│     ├── add.html
│     ├── display.html
│     ├── update.html
│     ├── search.html
│     └── component.html
```
# 💾 Database

## Users Table
Stores login information.
| Field |
|--------|
| Username |
| Password |
| Designation |

## Component Table
Stores aircraft engine component information.
- Component ID
- Component Name
- Engine Number
- Aircraft Model
- Installation Date
- Maintenance Status
- Next Service Date
- Remarks

# 🔑 Login Credentials

## Administrator
Username
admin
Password
admin123
Designation
Administrator

## Maintenance Engineer
Username
engineer1
Password
eng123
Designation
Maintenance Engineer

## Quality Inspector
Username
inspector1
Password
inspect123
Designation
Quality Inspector

## Technician
Username
technician1
Password
tech123
Designation
Technician

# ⚙️ Installation

## Clone the repository

```bash
git clone https://github.com/yourusername/HAL_QR_Project.git
```

## Open the project

```bash
cd HAL_QR_Project
```

## Install dependencies

```bash
pip install -r requirements.txt
```


## Configure MySQL
Create the database and required tables.
Update your MySQL credentials inside:

```
database.py
```

## Run the application

```bash
python app.py
```


Open your browser

```
http://127.0.0.1:5000
```

# 🔄 Project Workflow

1. User Login
2. Dashboard
3. Add Aircraft Component
4. Store Data in MySQL
5. Generate QR Code
6. View Components
7. Search Component
8. Update Maintenance Details
9. Delete Component
10. Logout

# 📱 QR Code Functionality
Whenever a new aircraft engine component is added:

- Component information is stored in MySQL.
- A unique QR code is generated automatically.
- The QR code can be downloaded.
- The QR code contains the component details for quick access.


# ✅ Advantages

- Digital maintenance records
- Faster component identification
- Reduced manual paperwork
- Easy maintenance tracking
- User-friendly interface
- QR Code-based identification
- Centralized database
- Efficient search functionality

# 🔮 Future Enhancements

- Mobile QR Scanner Integration
- RFID Integration
- Cloud Database
- Email/SMS Maintenance Alerts
- Maintenance Analytics Dashboard
- PDF Report Generation
- User Activity Logs
- Strong Password Encryption
- Role-Based Access Control
- Predictive Maintenance using AI


# 👩‍💻 Author
**Manvitha K**
B.Tech Computer Science Engineering





This project is developed for educational and internship purposes.
