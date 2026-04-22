import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By

@pytest.mark.parametrize("username,password,expected", [
    ("Admin","admin123", True),
    ("kiran","wrong123", False)
])
def test_login(username, password, expected):

    driver = webdriver.Edge()
    driver.get("https://opensource-demo.orangehrmlive.com/")

    driver.find_element(By.NAME,"username").send_keys(username)
    driver.find_element(By.NAME,"password").send_keys(password)
    driver.find_element(By.XPATH,"//button[@type='submit']").click()

    actual = "dashboard" in driver.current_url.lower()

    assert actual == expected

    driver.quit()