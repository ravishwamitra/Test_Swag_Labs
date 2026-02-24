import time

from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from resources import locators as lc

class FormPage(BasePage):

    ADD_TO_CART = (By.XPATH, lc.btn_AddtoBag_Bag)
    CART = (By.XPATH, lc.txt_Cart_Num)
    CHECKOUT = (By.ID, "checkout")

    FIRST_NAME = (By.ID, "first-name")
    LAST_NAME = (By.ID, "last-name")
    POSTAL_CODE = (By.ID, "postal-code")
    CONTINUE = (By.ID, "continue")
    FINISH=(By.XPATH, lc.btn_Finish)
    SUCCESS_MSG = (By.CLASS_NAME, "title")
    HEADER_MSG = (By.XPATH, lc.txt_Order_Complete_Header)
    BODY_MSG = (By.XPATH, lc.txt_Order_Complete_Text)

    def start_checkout(self):
        self.click(self.ADD_TO_CART)
        self.click(self.CART)
        self.click(self.CHECKOUT)

    def fill_form(self, first, last, postal):
        self.type(self.FIRST_NAME, first)
        self.type(self.LAST_NAME, last)
        self.type(self.POSTAL_CODE, postal)
        self.click(self.CONTINUE)
        self.click(self.FINISH)

        time.sleep(5)

    def is_checkout_page(self):
        time.sleep(2)
        return "Checkout" in self.get_text(self.SUCCESS_MSG)

    # def is_checkout_complete(self):
    #     message = self.get_text(lc.SUCCESS_MSG)
    #
    #     return (
    #             "Checkout" in message
    #             and "Thank you" in message
    #     )

    def is_checkout_complete(self):
        header = self.get_text(self.HEADER_MSG)
        body = self.get_text(self.BODY_MSG)

        return (
                "Checkout: Complete!" in header
                and "Thank you for your order!" in body
        )

