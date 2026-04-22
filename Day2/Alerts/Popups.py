from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.common.by import By
import time

serv_obj=Service(r"C:\Drivers\edgedriver_win64\msedgedriver.exe")
driver=webdriver.Edge(service=serv_obj)

#driver.get("https://the-internet.herokuapp.com/javascript_alerts")
#driver.maximize_window()

#driver.find_element(By.XPATH,"//*[@id='content']/div/ul/li[3]/button").click()

#alertwindow=driver.switch_to.alert
#time.sleep(2)
#print(alertwindow.text)

#alertwindow.send_keys("Hi guys")
#time.sleep(2)
#alertwindow.accept()
#alertwindow.dismiss()


driver.get("https://www.flipkart.com/")
driver.maximize_window()



input("Press Enter to close browser...")
driver.quit() 


