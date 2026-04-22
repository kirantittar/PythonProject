import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

from PageObjects.LoginPage import LoginPage
from PageObjects.RegisterPage import RegisterPage
from Utilities.Readproperties import ReadConfig
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

class Test_002_RegisterPage():
    baseURL=ReadConfig.getApplicationURL()

    def test_login(self,setup):
        self.driver=setup
        self.driver.implicitly_wait(10)
        self.driver.get(self.baseURL)
        self.driver.maximize_window()

        self.lp=LoginPage(self.driver)
        self.lp.SetEmail("abc@gmail.com")
        self.lp.ClickButton()

        self.driver.close()
        assert True

    def test_002_Registration(self,setup):


        self.driver=setup
        self.driver.implicitly_wait(10)



        self.driver.get(self.baseURL)
        self.driver.maximize_window()
        self.lp=LoginPage(self.driver)
        self.lp.SetEmail("abc@gmail.com")
        self.lp.ClickButton()

        element = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.ID, "Skills"))
        )

        self.driver.execute_script("arguments[0].scrollIntoView(true);", element)






        self.reg=RegisterPage(self.driver)
        self.reg.setFirstName('Kiran')
        self.reg.setLastName('Patil')
        self.reg.setaddress('Jay Bhavani Nagar')
        self.reg.setEmail('KiranPatil123@gmail.com')
        self.reg.setphone('1111111111')

        # scroll already done
        self.driver.execute_script("""
        var iframe = document.querySelector('iframe');
        if (iframe) iframe.remove();
        """)


        self.reg.checkboxMale()
        self.reg.checkboxCricket()
        self.reg.checkboxMovies()
        self.reg.checkboxhockey()
        self.reg.selectLanguage('English')
        self.driver.find_element(By.TAG_NAME, "body").click()
        self.reg.selectskills('C')

        self.reg.dropdownSelectCountry('India')

        self.driver.find_element(By.TAG_NAME, "body").click()
        self.reg.dropdownYear('2000')
        self.reg.dropdownMonth('February')
        self.reg.dropdownDay('12')
        self.reg.setpassword('Kiran@123')
        self.reg.setConfirmPassword('Kiran@123')
        self.reg.buttonSubmit()

        assert True


