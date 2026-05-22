from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.common.by import By
import time

serv_obj=Service(r"C:\Drivers\edgedriver_win64\msedgedriver.exe")
driver=webdriver.Edge(service=serv_obj)


driver.get("https://demo.nopcommerce.com/")
driver.maximize_window()

print(driver.title)
print(driver.current_url)
print(driver.page_source)

search_box=driver.find_element(By.XPATH,"//*[@id='small-searchterms']")

if search_box.is_displayed() and search_box.is_enabled():
    search_box.send_keys("mobile")
else:
    print('search_box is not ready')
print(search_box.is_displayed())
print(search_box.is_enabled())

button=driver.find_element(By.XPATH,"//*[@id='small-search-box-form']/button")

print("button is displayed or not:",button.is_displayed())

x=driver.find_element(By.XPATH,"//*[@id='pollanswers-1']")

print("is_selected or not?:",x.is_selected())
x.click()

print("is_selected or not?:",x.is_selected())

input("Press Enter to close browser...")
driver.quit()



