
from selenium import webdriver
from selenium.webdriver.common.by import By
from basic_functions import BasicFunctions

from time import sleep
from datetime import datetime, timedelta
from dotenv import load_dotenv
import os

# load essential credentials
load_dotenv()
ACCOUNT_EMAIL : str = os.environ["ACCOUNT_EMAIL"]
ACCOUNT_PASSWORD : str = os.environ["ACCOUNT_PASSWORD"]
GYM_URL : str = os.environ["GYM_URL"]

chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option('detach', True)

user_data_dir = os.path.join(os.getcwd(), "chrome_profile")

# save chrome profile to use repeatedly
chrome_options.add_argument(f"--user-data-dir={user_data_dir}")

# create the driver and goto website
driver = webdriver.Chrome(options=chrome_options)
driver.get(GYM_URL)

# input("Create the account manually, then press Enter to continue...")

bf = BasicFunctions(driver)

def retry(func, tries=7, delay=1):
    for i in range(tries):
        try:
            print(f"Try : {i + 1}")
            func()
            return
        except Exception as e:
            sleep(delay)
            print("Retrying...")
    raise Exception("Retry Failed")

def login_click():
    submit_button = driver.find_element(By.ID, 'submit-button')
    submit_button.click()
    print('Clicked submit button')

    bf.assert_url('schedule')

login = driver.find_element(By.ID, 'login-button')
login.click()
print('Clicked login button')

bf.wait_for_element(By.ID , 'email-input')
email_input = driver.find_element(By.ID, 'email-input')
email_input.send_keys(ACCOUNT_EMAIL)
print('Entered email')

password_input = driver.find_element(By.ID, 'password-input')
password_input.send_keys(ACCOUNT_PASSWORD)
print('Entered password')

retry(login_click)

days = ['tue','thu']
counter = [0, 0, 0, 0]
title_list = []
details_list = []

def print_status_and_update_data(status, title,):
    formatted_desc = f"{class_type.text} on {formatted_date}"
    title_list.append(title)
    details_list.append(formatted_desc)
    print(f"✅{status} : {formatted_desc}")

def get_next_day(day):
    day_map = {
        "mon" : 0,
        "tue" : 1,
        "wed" : 2,
        "thu" : 3,
        "fri" : 4,
        "sat" : 5,
        "sun" : 6,
    }
    target = day_map[day]
    today = datetime.today()
    days_ahead = (target - today.weekday()) % 7
    return today + timedelta(days=days_ahead)

def book_class():
    book_button.click()
    bf.wait_for_click(book_button)

for day in days:
    bf.scroll_to_element(By.XPATH, f"//div[contains(@id, 'day-group-') and contains(@id, '{day}')]")

    book_button = driver.find_element(By.XPATH , f"//div[contains(@id, 'day-group-') and contains(@id, '{day}')]//button[contains(@id, '1800')]")
    button_text = book_button.text
    class_type = driver.find_element(By.XPATH, "//h3[contains(@id, '1800')]")

    date_obj = get_next_day(day)
    formatted_date = date_obj.strftime("%a, %B %d")

    if button_text == 'Book Class':
        counter[0] += 1
        retry(book_class)
        print_status_and_update_data('Booked',"New Booking")

    elif button_text == 'Join Waitlist':
        counter[1] += 1
        retry(book_class)
        print_status_and_update_data('Joined waitlist for', "New Waitlist")

    elif button_text == 'Waitlisted':
        counter[2] += 1
        print_status_and_update_data('Already on waitlist', "Old Waitlist")

    else:
        counter[2] += 1
        print_status_and_update_data('Already Booked', "Old Booking")

counter[3] = sum(counter) - counter[3]

def verify_bookings():
    my_booking_element = driver.find_element(By.ID, 'my-bookings-link')
    my_booking_element.click()
    bf.assert_url('my-bookings')
    bookings = driver.find_elements(By.CLASS_NAME, 'MyBookings_bookingCard__VRdrR')
    print("\n\n---VERIFY BOOKINGS---")
    print("Expected Bookings : ", counter[3])
    print("Found Bookings : ", len(bookings))
    if counter[3] == len(bookings):
        print("✅ SUCCESS: All bookings verified!")
    else:
        print(f"❌ MISMATCH: Missing {counter[3] - len(bookings)} bookings")

print("---BOOKING-SUMMARY---")
print("Classes booked: ", counter[0])
print("Waitlists joined: ", counter[1])
print("Already booked/waitlisted: ", counter[2])
print("Total Tuesday and Thursday classes processed: ", counter[3])

print("\n\n---DETAILED CLASS LIST---")
for i in range(len(title_list)):
    print(f"[{title_list[i]}] {details_list[i]}")

retry(verify_bookings)



