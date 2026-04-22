from PageObjects.LoginPage import LoginPage, LoginPage
from selenium.webdriver.common.by import By
from Utilities.Readproperties import ReadConfig
import time

class Test_001_Login:
    baseURL=ReadConfig.getApplicationURL()

    def test_001_Login(self,setup):
        self.driver=setup
        self.driver.implicitly_wait(10)
        self.driver.get(self.baseURL)
        self.driver.maximize_window()
        self.driver.quit()


    def test_002_login(self,setup):
        self.driver=setup
        self.driver.implicitly_wait(10)
        self.driver.get(self.baseURL)
        self.driver.maximize_window()

        self.lp=LoginPage(self.driver)
        self.lp.SetEmail("abc@gmail.com")
        self.lp.ClickButton()
        time.sleep(3)

        act_title=self.driver.title
        assert act_title=="Register",'Login Page'
        self.driver.close()


