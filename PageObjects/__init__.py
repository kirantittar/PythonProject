from selenium.webdriver.common.by import By


class Login_Page:

    text_username=(By.ID,"username")
    text_password=(By.ID,"password")
    button_login=(By.XPATH," ")

    def __init__(self,driver):
        self.driver=driver

    def username(self,username):
        self.driver.find_element( *self.text_username).send_keys("kiran")

    def passowrd(self,password):
        self.driver.find_element(*self.text_password).send_keys('123')
    def login(self):
        self.driver.find_element(*self.button_login).click()

