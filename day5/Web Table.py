from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.common.by import By
import time

serv_obj=Service(r"C:\Drivers\edgedriver_win64\msedgedriver.exe")
driver=webdriver.Edge(service=serv_obj)

driver.get("https://testautomationpractice.blogspot.com/")
driver.maximize_window()
total_rows=driver.find_elements(By.XPATH,"//*[@name='BookTable']//tr")
print(len(total_rows))

total_col=driver.find_elements(By.XPATH,"//*[@name='BookTable']//tr[1]/th")
print(len(total_col))

#to capture specific value from specific row and column
data=driver.find_element(By.XPATH,"//*[@name='BookTable']//tr[5]/td[1]").text
print(data)

#read all rows and columns
#input("Press Enter to close browser...")
#driver.quit()