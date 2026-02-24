from selenium.webdriver.common.by import By

txb_Username = "//*[@id='user-name']"
txb_Password = "//*[@id='password']"
btn_Login = "//*[@id='login-button']"
txt_Title = "//div[text()='Swag Labs']"
btn_AddtoBag_Bag = "//button[@data-test='add-to-cart-sauce-labs-backpack']"
btn_Remove_Bag = "//button[@data-test='remove-sauce-labs-backpack']"
txt_Cart_Num="//span[@data-test='shopping-cart-badge']"
txt_Cart_Name="//div[@data-test='inventory-item-name']"
txt_Cart_Desc="//div[@data-test='inventory-item-desc']"
txt_Cart_Price="//div[@data-test='inventory-item-price']"
btn_Checkout = "//button[@id='checkout']"
txt_First_Name = "//input[@id='first-name']"
txt_Last_Name = "//input[@id='last-name']"
txt_Postal_Code = "//input[@id='postal-code']"
btn_Continue = "//input[@id='continue']"
txt_Subtotal="//div[@data-test='subtotal-label']"
txt_Tax="//div[@data-test='tax-label']"
btn_Finish = "//button[@id='finish']"
txt_Order_Complete_Header = "//h2[@data-test='complete-header']"
txt_Order_Complete_Text = "//div[@data-test='complete-text']"


def variable_xpath_add_to_cart_button(product_name):
    return (
        By.XPATH,
        f"//div[text()='{product_name}']/ancestor::div[@class='inventory_item']//button"
    )
# self.click(IL.add_to_cart_button("Sauce Labs Backpack"))