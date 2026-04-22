import pytest
from selenium import webdriver
from PageObjects.LoginPage import LoginPage
from Utilities.Readproperties import ReadConfig

@pytest.fixture()
def setup():
    driver = webdriver.Edge()
    driver.implicitly_wait(10)
    driver.maximize_window()
    yield driver
    driver.quit()


@pytest.fixture()
def login(setup):
    driver = setup
    baseURL = ReadConfig.getApplicationURL()
    driver.get(baseURL)

    # lp = LoginPage(driver)
    # lp.SetEmail("abc@gmail.com")
    # lp.ClickButton()

    return driver
