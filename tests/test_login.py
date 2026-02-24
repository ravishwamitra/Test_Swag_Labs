import json
from pages.login_page import LoginPage

def load_config():
    with open("resources/config.json") as f:
        return json.load(f)

def test_login_success(driver):
    config = load_config()
    # login = LoginPage(driver)
    print("Driver ID in test:", id(driver))
    login = LoginPage(driver)
    print("Driver ID in page:", id(login.driver))

    print("Current URL:", driver.current_url)
    print("Page title:", driver.title)
    login.load(config["URL"])
    login.login(config["STANDARD_USER"], config["PASSWORD"])

    assert login.is_logged_in()
