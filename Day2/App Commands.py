from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.common.by import By
import time

serv_obj=Service(r"C:\Drivers\edgedriver_win64\msedgedriver.exe")
driver=webdriver.Edge(service=serv_obj)

driver.get("https://www.instagram.com/")

print(driver.title)
print(driver.current_url)
print(driver.page_source)
driver.quit()