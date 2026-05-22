from selenium.webdriver.common.by import By


class LoginPage:
    text_email_id="email"
    button_LoginButton_XPATH="//img[@id='enterimg']"

    def __init__(self,driver):
        self.driver=driver

    def SetEmail(self,email):
        self.driver.find_element(By.ID,self.text_email_id).send_keys(email)

    def ClickButton(self):
        self.driver.find_element(By.XPATH,self.button_LoginButton_XPATH).click()

Class LoginPage1:

    text_name=(By.ID," username")
    text_password=(By.ID," password")

    def __init__(self,driver):
        self.driver=driver
    def username(self,username):
        self.driver.find_element(*self.text_name).send_keys(username)