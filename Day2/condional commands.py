from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.common.by import By
import time

serv_obj=Service(r"C:\Drivers\edgedriver_win64\msedgedriver.exe")
driver=webdriver.Edge(service=serv_obj)

driver.get("https://demo.nopcommerce.com/")
driver.maximize_window()

search_box=driver.find_element(By.XPATH,"//*[@id='small-searchterms']")
print("Displayed:",search_box.is_displayed())
print("Enabled:",search_box.is_enabled())
radio_button=driver.find_element(By.XPATH,"//input[@id='pollanswers-1']")
radio_button1=driver.find_element(By.XPATH,"//input[@id='pollanswers-2']")

print(radio_button.is_selected())
print(radio_button.is_selected())
radio_button.click()


print("After selecting button:",radio_button.is_selected())
print("Button NOT selected:",radio_button1.is_selected())


#input("Press Enter to close browser...")
driver.quit()