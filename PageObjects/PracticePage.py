from selenium.webdriver.common.by import By


class Practice:

    text_username_name=(By.NAME,"username")
    text_password_name=(By.NAME,"password")
    botton_login_XPATH=(By.XPATH,"//button[@type='submit']")

    def __init__(self,driver):
        self.driver=driver

    def username(self,username):
        self.driver.find_element(*self.text_username_name).send_keys(username)

    def password(self,password):
        self.driver.find_element(*self.text_password_name).send_keys(password)

    def loginbutton(self):
        self.driver.find_element(*self.botton_login_XPATH).click()

