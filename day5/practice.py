
driver.find_element(By.XPATH,"//input[@placeholder='Username']").send_keys('Admin')
driver.find_element(By.XPATH,"//input[@placeholder='Password']").send_keys("admin123")
driver.find_element(By.XPATH,"//button[@type='submit']").click()
input("Press Enter to close browser...")
driver.quit()

