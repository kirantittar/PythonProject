from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.common.by import By
import time

serv_obj=Service(r"C:\Drivers\edgedriver_win64\msedgedriver.exe")
driver=webdriver.Edge(service=serv_obj)

driver.get("https://www.amazon.in/")
driver.maximize_window()
driver.get("https://www.flipkart.com/")

driver.back()
driver.forward()
driver.refresh()

input("Press Enter to close browser...")
driver.quit()