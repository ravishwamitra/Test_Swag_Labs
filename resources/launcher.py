import resources.locators as locators
import json
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
import time

# Automatically downloads the correct ChromeDriver version and sets up the service

# config_path=

def get_config():
    # config_path="..\\resources\\config.json"
    with open("resources/config.json", "r") as read_file:
        return json.load(read_file)

def get_driver():
    # options = webdriver.ChromeOptions()
    # options.add_argument("--headless")
    services = Service(ChromeDriverManager().install())
    config=get_config()
    options = Options()

    prefs = {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.password_manager_leak_detection": False,
        "profile.default_content_setting_values.notifications": 2,
    }

    options.add_experimental_option("prefs", prefs)

    driver = webdriver.Chrome(service=services, options=options)
    driver.maximize_window()
    return driver

