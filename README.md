# 🏋️ Gym Class Booking Automation

A Python automation script that uses Selenium WebDriver to automatically log in to a gym booking portal, book available classes, join waitlists when classes are full, and verify successful bookings.

The project demonstrates practical QA automation concepts such as explicit waits, retry mechanisms, dynamic date handling, reusable helper functions, and end-to-end workflow validation.

---

## ✨ Features

* 🔐 Automatic login using environment variables
* 📅 Dynamically finds the next occurrence of specified weekdays
* 🎯 Automatically books available classes
* ⏳ Joins the waitlist when classes are full
* 🔄 Built-in retry mechanism for handling transient failures
* 📜 Scrolls to elements before interaction
* ✅ Verifies bookings after completion
* 📊 Displays a booking summary with detailed status information
* ♻️ Modular utility functions for Selenium interactions

---

## 🛠️ Tech Stack

* Python 3
* Selenium WebDriver
* ChromeDriver
* python-dotenv

---

## 📁 Project Structure

```text
.
├── main.py                 # Main automation workflow
├── basic_functions.py      # Reusable Selenium helper functions
├── .env                    # Environment variables (not committed)
├── chrome_profile/         # Persistent Chrome profile
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/gym-booking-automation.git
cd gym-booking-automation
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it:

**Windows**

```bash
.venv\Scripts\activate
```

**macOS/Linux**

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file in the project root.

```env
ACCOUNT_EMAIL=your_email@example.com
ACCOUNT_PASSWORD=your_password
GYM_URL=https://your-gym-booking-url.com
```

---

## ▶️ Usage

Run the automation using:

```bash
python main.py
```

The script will:

1. Open the booking website.
2. Log in automatically.
3. Find the next configured class days.
4. Book available classes.
5. Join waitlists when necessary.
6. Verify bookings.
7. Display a booking summary.

---

## 📋 Example Output

```text
Clicked login button
Entered email
Entered password

New Booking: Yoga on Tue, July 07
Joined waitlist for: HIIT on Thu, July 09

---BOOKING SUMMARY---

Classes booked: 1
Waitlists joined: 1
Already booked/waitlisted: 2

SUCCESS: All bookings verified!
```

---

## 📚 Concepts Demonstrated

* Selenium WebDriver
* Explicit Waits
* Action Chains
* Dynamic XPath Locators
* Retry Logic
* Page Synchronization
* Environment Variable Management
* Modular Automation Design
* End-to-End Test Automation

---

## 🚀 Future Improvements

* Email notifications after booking
* Support for multiple class time slots
* Configurable booking schedule
* Headless browser execution
* Logging to file
* Screenshot capture on failures
* CI/CD integration with GitHub Actions
* Docker support

---

## 📄 License

This project is intended for educational and portfolio purposes.
