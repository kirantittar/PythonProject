import pytest
import wait
from selenium import webdriver
from selenium.webdriver.edge.service import Service


@pytest.fixture
def setup():

    serv_obj=Service(r"C:\Drivers\edgedriver_win64\msedgedriver.exe")
    driver=webdriver.Edge(service=serv_obj)

    driver.implicitly_wait(10)
    driver.get("https://opensource-demo.orangehrmlive.com/")
    driver.maximize_window()
    yield driver
    driver.quit()
