
import pytest
import time

from selenium.webdriver.common import keys
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from Practice.conftest import setup

# URL Verification
# Write a test case to:
# Open a website
# Verify current URL contains "login"

# def test_login(setup):
#     driver=setup
#     time.sleep(2)
#     assert 'login' in driver.current_url.lower()

#*****************************************************
#
# Placeholder Text Check
#
# Write a test case to:
#
# Locate username field
# Verify placeholder is "Username"

# Password Field Type
# Write a test case to:
# Locate password input
# Verify its type is "password"

# Button Enabled Check
# Write a test case to:
# Locate login button
# Verify it is enabled

# Empty Username Validation
# Write a test case to:
# Enter password only
# Click login
# Verify username field shows validation (error / required)

# 5. Empty Username Validation
# Write a test case to:
# Enter password only
# Click login
# Verify username field shows validation (error / required)

# def test_login(setup):
#     driver=setup
#     username=driver.find_element(By.XPATH,"//input[@placeholder='Username']")
#     time.sleep(2)
#     #assert username.get_attribute('placeholder')=='Username','username value not match'
#     pwd=driver.find_element(By.XPATH,"//input[@placeholder='Password']")
#     pwd.send_keys('admin123')
#     assert pwd.get_attribute('type')=='password'
#     button=driver.find_element(By.XPATH,"//button[@type='submit']")
#     button.click()
#     assert button.is_displayed(),'button not displayed'
#     assert button.is_enabled(),'button is disabled'
#     error_msg=driver.find_element(By.XPATH,"//*[@id='app']/div[1]/div/div[1]/div/div[2]/div[2]/form/div[1]/div/span").text
#     assert error_msg=='Required','error message not displayed'

#*******************************************
#
# Clear Input Field Test
# Write a test case to:
# Enter text in username field
# Clear the field
# Verify field is empty
#
# def test_login(setup):
#     driver=setup
#     username=driver.find_element(By.XPATH,"//input[@placeholder='Username']")
#     time.sleep(1)
#     username.send_keys('Admin')
#     time.sleep(1)
#     #username.clear()
#     username.send_keys(Keys.DELETE)
#     time.sleep(10)
#     #username = driver.find_element(By.XPATH, "//input[@placeholder='Username']")
#     assert username.get_attribute('value')=="",'username entered'

#********************************************
#
# 8. Invalid Login Error Message
# Write a test case to:
# Enter wrong username & password
# Click login
# Verify error message contains "Invalid"


#
# def test_login(setup):
#     driver=setup
#     username = driver.find_element(By.XPATH, "//input[@placeholder='Username']")
#     username.send_keys('Adminbhau')
#     pwd = driver.find_element(By.XPATH, "//input[@placeholder='Password']")
#     pwd.send_keys('adminbhau123')
#     button=driver.find_element(By.XPATH,"//button[@type='submit']")
#     button.click()
#     time.sleep(2)
#     error_msg=driver.find_element(By.XPATH,"//*[@id='app']/div[1]/div/div[1]/div/div[2]/div[2]/div/div[1]/div[1]/p").text
#     # assert error_msg=="Invalid credentials","Invalid username or password"
#     assert "Invalid" in error_msg,"Invalid username or password"
#****************************************************
#
# Page Refresh Behavior
# Write a test case to:
# Enter username
# Refresh page
# Verify field is cleared

# def test_login(setup):
#     driver=setup
#     username = driver.find_element(By.XPATH, "//input[@placeholder='Username']")
#     username.send_keys('Adminbhau')
#     time.sleep(1)
#     driver.refresh()
#     time.sleep(1)
#     username = driver.find_element(By.XPATH, "//input[@placeholder='Username']")
#     assert username.get_attribute('value')=="","username is not empty"

#********************************
# . Forgot Password Link
# Write a test case to:
# Locate “Forgot Password” link
# Click it
# Verify navigation to reset page

# def test_forgot_password(setup):
#     driver=setup
#     forgot=driver.find_element(By.XPATH,"//p[@class ='oxd-text oxd-text--p orangehrm-login-forgot-header']")
#     forgot.click()
#     time.sleep(2)
#     assert "requestpasswordresetcode" in driver.current_url.lower(), "navigation failed"

    # assert "https: // opensource - demo.orangehrmlive.com / web / index.php / auth / requestPasswordResetCode" in driver.current_url.lower()
    # time.sleep(2)
#********************************************************
#
#
# def test_login(setup):
#     driver=setup
#     username = driver.find_element(By.XPATH, "//input[@placeholder='Username']")
#     pwd = driver.find_element(By.XPATH, "//input[@placeholder='Password']")
#     username.send_keys('Admin')
#     time.sleep(2)
#
#     act=ActionChains(driver)
#     act.key_down(Keys.CONTROL)
#     act.send_keys('a')
#     act.key_up(Keys.CONTROL)
#     act.perform()
#     time.sleep(2)
#
#     act.key_down(Keys.CONTROL)
#     act.send_keys('c')
#     act.key_up(Keys.CONTROL)
#     act.perform()
#     time.sleep(2)
#
#     act.send_keys(Keys.TAB).perform()
#     act.key_down(Keys.CONTROL)
#     act.send_keys('v')
#     act.key_up(Keys.CONTROL)
#     act.perform()
#     time.sleep(2)
#     act.send_keys(Keys.TAB).perform()
#     #button=driver.find_element(By.XPATH,"//button[@type='submit']")
#     act.key_down(Keys.ENTER)
#     act.key_up(Keys.ENTER)
#     time.sleep(2)
#     assert pwd.get_attribute('value')=='Admin','copy paste'

#********************************************************
#
# Wait for Element (Explicit Wait)
# Write a test case to:
# Open login page
# Wait until username field is visible
# Enter username
# Verify value entered
#
# def test_username(setup):
#     driver=setup
#     mywait=WebDriverWait(driver,10)
#     username=mywait.until(EC.presence_of_element_located ((By.XPATH,"//input[@placeholder='Username']")))
#     username.send_keys('Admin')
#     assert username.get_attribute('value')=='Admin'

#***********************************************************
#
# Login and Verify Dashboard URL
# Write a test case to:
# Enter valid username & password
# Click login
# Wait for dashboard page
# Verify URL contains "dashboard"
#
# def test_login(setup):
#     driver=setup
#     mywait=WebDriverWait(driver,10)
#     username=mywait.until(EC.presence_of_element_located((By.XPATH,"//input[@placeholder='Username']")))
#     username.send_keys('Admin')
#     pwd=mywait.until(EC.presence_of_element_located((By.XPATH,"//input[@placeholder='Password']")))
#     pwd.send_keys("admin123")
#     button=mywait.until(EC.presence_of_element_located((By.XPATH,"//button[@type='submit']")))
#     button.click()
#     wait.until(EC.url_contains("dashboard"))
#     assert 'dashboard'in driver.current_url.lower()

#*************************************************

# Invalid Login with Wait
# Write a test case to:
# Enter wrong credentials
# Click login
# Wait for error message
# Verify message contains "Invalid"
#
# def test_login(setup):
#     driver=setup
#     mywait=WebDriverWait(driver,10)
#     username=mywait.until(EC.presence_of_element_located((By.XPATH,"//input[@placeholder='Username']")))
#     username.send_keys('Admin')
#     pwd=mywait.until(EC.presence_of_element_located((By.XPATH,"//input[@placeholder='Password']")))
#     pwd.send_keys('rajababu123')
#     button=mywait.until(EC.presence_of_element_located((By.XPATH,"//button[@type='submit']")))
#     button.click()
#     error_msg=mywait.until(EC.visibility_of_element_located((By.XPATH,"//*[@id='app']/div[1]/div/div[1]/div/div[2]/div[2]/div[1]/div[1]/div[1]/p")))
#     assert "Invalid" in error_msg.text,'Error msg not displayed'
#
#********************************************************
# Dropdown Handling
#
# Write a test case to:
# Navigate to a page with dropdown
# Select an option
# Verify selected value
# 👉 (Hint: use Select class)
#
# def test_dropdown(setup):
#     driver=setup
#     mywait=WebDriverWait(driver,10)
#     dropdown=mywait.until(EC.visibility_of_element_located((By.XPATH,"//select[@id='Skills']")))
#     #dropdown.click()
#     skills=Select(dropdown)
#     skills.select_by_visible_text("C")
#     selected_option=skills.first_selected_option.text
#     assert selected_option=="C",'Dropdown selection failed'

#******************************************
#
# 5. Alert Handling
# Write a test case to:
# Trigger an alert
# Switch to alert
# Accept alert
# Verify alert handled successfully
#
# def test_alert(setup):
#     driver=setup
#     mywait=WebDriverWait(driver,10)
#     act=ActionChains(driver)
#     SwitchTo=driver.find_element(By.XPATH,"//a[normalize-space()='SwitchTo']")
#     act.move_to_element(SwitchTo)
#     act.click().perform()
#
#     Alerts=mywait.until(EC.visibility_of_element_located((By.LINK_TEXT,"Alerts")))
#     act.move_to_element(Alerts)
#     act.click().perform()
#     button=driver.find_element(By.XPATH,"//button[@class='btn btn-danger']")
#     button.click()
#     alert=driver.switch_to.alert
#     text=alert.text
#     print(text)
#     alert.accept()
#     assert "alert" in text.lower()
#
#**************************************************************
# 6. iFrame Handling
# Write a test case to:
# Switch to iframe
# Enter text in input field
# Switch back to main page
# Verify main page element

# def test_frames(setup):
#     driver=setup
#     mywait=WebDriverWait(driver,10)
#     act=ActionChains(driver)
#
#     SwitchTo=mywait.until(EC.visibility_of_element_located((By.XPATH,"//a[normalize-space()='SwitchTo']")))
#     act.move_to_element(SwitchTo)
#     act.click().perform()
#     frames=mywait.until(EC.visibility_of_element_located((By.XPATH,"//a[normalize-space()='Frames']")))
#     act.click().perform()
#     x=driver.switch_to.frame("singleframe")
#     x.send_keys('Admin')
#     print(x)
#     assert 'Admin' in x,'wrong code'

#****************************************************

# Login Button Enabled/Disabled
# Write a test case to:
# Open login page
# Keep fields empty → verify login button is disabled
# Enter username & password
# Verify login button becomes enabled

# def test_login(setup):
#     driver=setup
#     username=driver.find_element(By.XPATH,"//input[@placeholder='Username']")
#     pwd=driver.find_element(By.XPATH,"//input[@placeholder='Password']")
#     button=driver.find_element(By.XPATH,"//button[@type='submit']")
#     assert button.is_displayed(),'button not visible'
#     assert not button.is_enabled(),"button enabled"
#     username.send_keys('Admin')
#     pwd.send_keys('admin123')
#     assert button.is_enabled(),"button Not enabled"

#(*************************************
# Error Message Visibility
#
# Write a test case to:
# Click login without entering data
# Wait for error message
# Verify message is displayed

# def test_login(setup):
#     driver=setup
#     button=driver.find_element(By.XPATH,"//button[@type='submit']")
#     button.click()
#     error_msg=driver.find_element(By.XPATH,"//*[@id='app']/div[1]/div/div[1]/div/div[2]/div[2]/form/div[1]/div/span").text
#     error_msg1=driver.find_element(By.XPATH,"//*[@id='app']/div[1]/div/div[1]/div/div[2]/div[2]/form/div[2]/div/span").text
#     assert 'required' in error_msg.lower(),'error_msg not displayed'
#     assert 'required' in error_msg1.lower(),'error_msg not displayed'
#***********************************************************

# Clear and Re-enter Text
# Write a test case to:
# Enter username
# Clear the field
# Enter new username
# Verify updated value

# def test_username(setup):
#     driver=setup
#     mywait=WebDriverWait(driver,10)
#     username=mywait.until(EC.visibility_of_element_located((By.XPATH,"//input[@placeholder='Username']")))
#     username.send_keys('Rajababu')
#     time.sleep(2)
#     username.send_keys(Keys.DELETE)
#     #username.clear()
#     time.sleep(2)
#     username.send_keys('Admin')
#     time.sleep(2)
#     assert username.get_attribute('value')=='Admin','incorrect username'
#***************************************************

# URL Change After Login
# Write a test case to:
# Enter valid credentials
# Click login
# Wait for page load
# Verify URL changed from login → dashboard
#
# def test_login(setup):
#     driver=setup
#     mywait=WebDriverWait(driver,10)
#     username=mywait.until(EC.visibility_of_element_located((By.XPATH,"//input[@placeholder='Username']")))
#     username.send_keys('Admin')
#     pwd=mywait.until(EC.visibility_of_element_located((By.XPATH,"//input[@placeholder='Password']")))
#     pwd.send_keys('admin123')
#     button=driver.find_element(By.XPATH,"//button[@type='submit']")
#     button.click()
#     assert 'dashboard' in driver.current_url.lower()
#
#***********************************************
#
# Multiple Elements Count
#
# Write a test case to:
#
# Find all menu items (or links)
# Store them in list
# Verify count is greater than 5

# def test_login(setup):
#     driver=setup
#     links=driver.find_elements(By.TAG_NAME,"a")
#     print(len(links))
#     for i in links:
#         print(i)
#     assert len(links)>0,'links are empty'

#*****************************************************

# Verify Placeholder Text
#
# Write a test case to:
#
# Locate username field
# Verify placeholder = "Username"
#
# def test_username(setup):
#     driver=setup
#     mywait=WebDriverWait(driver,10)
#     username=mywait.until(EC.visibility_of_element_located((By.XPATH,"//input[@placeholder='Username']")))
#     pwd=mywait.until(EC.visibility_of_element_located((By.XPATH,"//input[@placeholder='Password']")))
#     assert username.get_attribute("placeholder")=="Username",'username not there'
#     assert pwd.get_attribute("placeholder")=="Password",'password not there'

#********************************************************

# Wait for Element to be Clickable
#
# Write a test case to:
#
# Wait for login button using explicit wait
# Click it
# Verify action happens

# def test_login(setup):
#     driver=setup
#     mywait=WebDriverWait(driver,10)
#
#     username=driver.find_element(By.XPATH,"//input[@placeholder='Username']")
#     pwd=driver.find_element(By.XPATH,"//input[@placeholder='Password']")
#     button=mywait.until(EC.visibility_of_element_located((By.XPATH,"//button[@type='submit']")))
#     assert button.is_displayed(),'button not visible'
#     #assert not button.is_enabled(),'button not disabled'
#     username.send_keys('Admin')
#     pwd.send_keys('admin123')
#     assert button.is_enabled(),'button enaled'
#     button.click()
#
#     assert 'dashboard' in driver.current_url.lower()

#*************************************************************

# Page Refresh Handling
#
# Write a test case to:
#
# Enter username
# Refresh page
# Verify field is cleared
#
# def test_login(setup):
#
#     driver=setup
#     mywait=WebDriverWait(driver,10)
#     username=mywait.until(EC.visibility_of_element_located((By.XPATH,"//input[@placeholder='Username']")))
#     username.send_keys('Admin')
#     time.sleep(2)
#     driver.refresh()
#     time.sleep(2)
#     username=mywait.until(EC.visibility_of_element_located((By.XPATH,"//input[@placeholder='Username']")))
#     assert username.get_attribute('value')=="",'username is not entered'
#????????????????????????????????????????????????

# Mouse Hover + Click

# Write a test case to:
#
# Hover over menu (like “Admin” or “SwitchTo”)
# Click submenu
# Verify navigation
#
# def test_login(setup):
#     driver=setup
#     mywait=WebDriverWait(driver,10)
#     SwitchTo=mywait.until(EC.visibility_of_element_located((By.XPATH,"//a[normalize-space()='SwitchTo']")))
#     act=ActionChains(driver)
#     act.move_to_element(SwitchTo).click().perform()
#     frames=driver.find_element(By.XPATH,"//a[normalize-space()='Alerts']")
#     act.move_to_element(frames).click().perform()
#     assert 'automationtesting' in driver.current_url.lower(),'incorrect url'
#*********************************************************

#
# Section 1: Locators & WebElements
# Write a test to:
# Open a login page
# Enter username & password
# Click login using XPath contains()
#
# def test_login(setup):
#     driver=setup
#     mywait=WebDriverWait(driver,10)
#     username=mywait.until(EC.visibility_of_element_located((By.XPATH,"//input[@placeholder='Username']")))
#     pwd=mywait.until(EC.visibility_of_element_located((By.XPATH,"//input[@placeholder='Password']")))
#     username.send_keys('Admin')
#     pwd.send_keys('admin123')
#     button=mywait.until(EC.visibility_of_element_located((By.XPATH,"//button[@type='submit']")))
#     button.click()
#     assert 'dashboard' in driver.current_url.lower()

#************************************************

# Write a test to:
# Verify error message when invalid login
# Use CSS Selector
#
# Write a test to:
# Verify button is enabled/disabled
#
# def test_login(setup):
#     driver=setup
#     username=driver.find_element(By.CSS_SELECTOR,"input[name='username']")
#     username.send_keys('Admin')
#     pwd=driver.find_element(By.CSS_SELECTOR,"input[placeholder='Password']")
#     pwd.send_keys('admin1')
#
#     button=driver.find_element(By.CSS_SELECTOR,"button[type='submit']")
#     assert button.is_enabled(),'button not enabled'
#     button.click()
#     error_msg=driver.find_element(By.XPATH,"//*[@id='app']/div[1]/div/div[1]/div/div[2]/div[2]/div/div[1]/div[1]/p")
#     assert 'Invalid credentials' in error_msg.text,'valid login'

#**************************
#
# def test_login(setup):
#     driver=setup
#     mywait=WebDriverWait(driver,10)
#     username=driver.find_element(By.XPATH,"//input[@placeholder='Username']")
#     username.send_keys('Admin')
#     pwd=driver.find_element(By.XPATH,"//input[@placeholder='Password']")
#     pwd.send_keys('admin123')
#     button=mywait.until(EC.visibility_of_element_located((By.XPATH,"//button[@type='submit']")))
#     button.click()
#     assert 'dashboard' in driver.current_url.lower()













