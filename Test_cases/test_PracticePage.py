
from selenium.webdriver.common.by import By
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from PageObjects.PracticePage import Practice
import time

#
#class Test_login:
#
#     @pytest.mark.parametrize("username,password,expected",[('Admin','admin123',True),
#                                                            ('Admin','wali',True),
#                                                            ('kamli','admin123',False),
#                                                            ('EEVE','ERFWEF234',False)])
#
#
#     def test_login(self,driver,username,password,expected):
#
#
#
#         driver.get("https://opensource-demo.orangehrmlive.com/")
#
#         lp=Practice(driver)
#         lp.username(username)
#         lp.password(password)
#         lp.loginbutton()
#         time.sleep(2)
#
#
#         if "dashboard" in driver.current_url.lower():
#             actual = True
#         else:
#             actual = False
#
#         # ✅ FINAL ASSERTION
#         assert actual == expected
#
#         driver.quit()
#
# def test_login():
#     driver=webdriver.Edge()
#
#     driver.get("https://www.amazon.com/")
#     time.sleep(3)
#     driver.switch_to.new_window('tab')
#     time.sleep(3)
#     driver.get("https://www.flipkart.com/")
#     time.sleep(3)
#
#     driver.close()


# def test_login():
#     driver=webdriver.Edge()
#     driver.get("https://www.amazon.com/")
# 6yh    time.sleep(3)
#     driver.find_element(By.XPATH,"//div[@class='a-section a-spacing-none _Zmx1a_fluidImageContainer_2SOMr']//img[@alt='Get your game on']").click()
#     time.sleep(3)
#
#     cookies=driver.get_cookies()
#     print(len(cookies))
#     driver.quit()
#
#     for i in cookies:
#         print(i)

    # cookies=driver.add_cookie({'name':'Kiran'})
    # for c in cookies:
    #    print(c.get('name'))
    # driver.delete_cookies('name')
    # driver.delete_all_cookies()

#**************************************
#
# @pytest.mark.parametrize('username,password',[('Admin','admin123'),('kiran','kiran123'),('aj','lkSF234')])
#
# def test_login(username,password):
#     driver=webdriver.Edge()
#     mywait=WebDriverWait(driver,10)
#     driver.get("https://opensource-demo.orangehrmlive.com/")
#     driver.maximize_window()
#     mywait.until(EC.presence_of_element_located((By.NAME,"username"))).send_keys(username)
#     mywait.until(EC.visibility_of_element_located((By.NAME,"password"))).send_keys(password)
#     mywait.until(EC.visibility_of_element_located((By.XPATH,"//button[@type='submit']"))).click()
#     act_title=driver.title
#     assert 'OrangeHRM' in act_title,'not login'

#*******************************
#It reads data from Excel file and stores it in a list
from opnepyx import load_workbook
def get_data():
    wb=load_workbok('data.xlsx')




















