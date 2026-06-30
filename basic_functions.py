from time import sleep

from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.remote.webdriver import WebDriver

class BasicFunctions:

    def __init__(self, driver : WebDriver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def wait_for_element(self, by, value):
        return self.wait.until(
            EC.visibility_of_element_located((by, value))
        )

    def wait_for_element_and_click(self, by, value):
        element = self.wait.until(
            EC.element_to_be_clickable((by, value))
        )
        element.click()

    def assert_url(self, text, timeout=10):
        self.wait.until(EC.url_contains(text))
        print('asserting url..')
        assert text in self.driver.current_url

    def scroll_to_element(self, by, value):
        element = self.wait.until(EC.presence_of_element_located((by, value)))
        print('scrolling to element..')
        ActionChains(self.driver).move_to_element(element).perform()
        return element

    def wait_for_click(self, button):
        sleep(5)
        self.wait.until(
            lambda driver: button.text in ("Booked", "Waitlisted")
        )
