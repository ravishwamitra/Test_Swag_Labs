import json
from selenium.webdriver.common.by import By
from pages.base_page import BasePage
# from selenium.webdriver.support.expected_conditions import alert_is_present
# from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC, wait
from resources import locators as lc
from selenium.common.exceptions import TimeoutException


# config_path="resources/config.json"
# with open(config_path, "r") as read_file:
#     config = json.load(read_file)
# username = config["STANDARD_USER"]
# password = config["PASSWORD"]



class LoginPage(BasePage):

    USERNAME = (By.XPATH, lc.txb_Username)
    PASSWORD = (By.ID, "password")
    LOGIN_BTN = (By.ID, "login-button")
    DASHBOARD = (By.XPATH, lc.txt_Title)

    def load(self, url):
        self.driver.get(url)

    def login(self, username, password):
        self.type(self.USERNAME, username)
        self.type(self.PASSWORD, password)
        self.click(self.LOGIN_BTN)

        # wait.WebDriverWait(self.driver, 10).until(EC.alert_is_present()).accept()

    # def handle_alert_if_present(self):
    #     try:
    #         alert = self.wait.until(EC.alert_is_present())
    #         alert.accept()
    #     except TimeoutException:
    #         pass

    def is_logged_in(self):
        try:
            return self.find_element(self.DASHBOARD).is_displayed()
        except TimeoutException:
            return False

        # try:
        #     self.wait.until(EC.url_contains("inventory.html"))
        #     return True
        # except TimeoutException:
        #     return False
