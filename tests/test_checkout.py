import json
from pages.login_page import LoginPage
from pages.checkout_page import FormPage
from resources.faker_utils import generate_user_data

def load_config():
    with open("resources/config.json") as f:
        return json.load(f)

def test_checkout_form(driver):
    config = load_config()

    login = LoginPage(driver)
    form = FormPage(driver)

    login.load(config["URL"])
    login.login(config["STANDARD_USER"], config["PASSWORD"])

    data = generate_user_data()

    form.start_checkout()
    form.fill_form(
        data["first_name"],
        data["last_name"],
        data["postal_code"]
    )

    assert form.is_checkout_page()
