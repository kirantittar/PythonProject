import pytest
import time

from selenium.webdriver.common.by import By

from Practice.conftest import setup

#*******************************
# Basic Equality Test
# Write a test case to verify:
# A function add(a, b) returns the correct sum

# def test_Equality():
#     a=7
#     b=9
#     add=a+b
#     assert add==1,'wrong addition'

#********************************************

# String Comparison
# Write a test case to check:
# Function get_username() returns "admin"

# def test_name(setup):
#     driver=setup
#     username=driver.find_element(By.XPATH,"//input[@placeholder='Username']")
#     username.send_keys("Admin")
#     assert username.get_attribute('value')=='Admin'

#***************************************************

# 3. Contains Check (Very Common)
# Write a test case to verify:
# "dashboard" is present in a URL string returned by a function get_url()

# def test_url_check(setup):
#     driver=setup
#     assert 'login' in driver.current_url.lower()

# #*****************************************
# 4. List Contains Element
# Write a test case to check:
# A function get_items() returns a list containing "laptop"
#
# def test_list():
#     #driver=setup
#     list1=['mobile','laptop','phone','fb']
#     assert 'laptop' in list1,'laptop not in list1'
#     assert 'camera' not in list1,'camera not in list'

#******************************************************

# 5. Boolean Validation
# Write a test case:
# Function is_logged_in() returns True

# def test_log_in(setup):
#     driver=setup
#     username=driver.find_element(By.XPATH,"//input[@placeholder='Username']")
#     username.send_keys('Admin')
#
#     pwd=driver.find_element(By.XPATH,"//input[@placeholder='Password']")
#     pwd.send_keys('admin123')
#
#     assert username.get_attribute("value")=='Admin','incorrect username'
#     assert pwd.get_attribute('value')=='admin123','password incoorect'
#     button=driver.find_element(By.XPATH,"//button[@type='submit']")
#     button.click()
#
#     assert 'dashboard' in driver.current_url.lower()

#****************************************************
#
# Login Page Title Validation
# Write a test case to:
# Open login page
# Verify page title is "OrangeHRM"

# def test_login_page(setup):
#     driver=setup
#     assert 'OrangeHRM' in driver.title,'login failed'

#*****************************************************
#
# 2. Input Field Validation
# Write a test case to:
# Enter username = "Admin"
# Verify the value inside input field using get_attribute("value")

# def test_login_check(setup):
#     driver=setup
#     username=driver.find_element(By.XPATH,"//input[@placeholder='Username']")
#     username.send_keys('Admin')
#     assert username.get_attribute('value')=='Admin','username is incorrect'
#********************************************

# Password Field Validation
# Write a test case to:
# Enter password
# Verify password field is not empty

# def test_login_page(setup):
#     driver=setup
#     pwd=driver.find_element(By.XPATH,"//input[@placeholder='Password']")
#     pwd.send_keys('admin123')
#     assert pwd.get_attribute('value') !="",'password field is not filled'
# **************************************************


# 4. Login Button Click
# Write a test case to:
# Click login button
# Verify URL contains "dashboard"

# def test_login(setup):
#     driver=setup
#     username=driver.find_element(By.XPATH,"//input[@placeholder='Username']")
#     username.send_keys('Admin')
#     pwd=driver.find_element(By.XPATH,"//input[@placeholder='Password']")
#     pwd.send_keys('admin123')
#     button=driver.find_element(By.XPATH,"//button[@type='submit']")
#     button.click()
#
#     assert 'dashboard' in driver.current_url.lower()

#**********************************************************

# Invalid Login Test
# Write a test case to:
# Enter wrong username/password
# Click login
# Verify error message is displayed

# . URL Validation
#
# Write a test case to:
#
# Open login page
# Verify URL contains "auth/login"

# def test_login(setup):
#     driver=setup
#     username=driver.find_element(By.XPATH,"//input[@placeholder='Username']")
#     username.send_keys('Admin')
#     pwd=driver.find_element(By.XPATH,"//input[@placeholder='Password']")
#     pwd.send_keys('admin123')
#     button=driver.find_element(By.XPATH,"//button[@type='submit']")
#     button.click()
#     assert 'dashboard' in driver.current_url.lower(),'login failed'

#**************************************

# #Element Visibility Check
#
# Write a test case to:
#
# Check if login button is visible
# Use .is_displayed()

# Element Enabled Check
# Write a test case to:
# Check login button is enabled before clicking

# def test_login_button(setup):
#     driver=setup
#     button=driver.find_element(By.XPATH,"//button[@type='submit']")
#     assert button.is_displayed(),'button is not visible'
#     assert button.is_enabled(),'button is not enabled'

#**************************************************

# Placeholder Validation
# Write a test case to:
# Locate username field
# Verify placeholder text is "Username"

# def test_username(setup):
#     driver=setup
#     username=driver.find_element(By.XPATH,"//input[@placeholder='Username']")
#     assert username.get_attribute('placeholder')=='Username','Usernameis not in placeholder'

#************************************************

# 2. Clear Input Field Test
# Write a test case to:
# Enter username
# Clear the field
# Verify field is empty

# def test_username(setup):
#     driver=setup
#     username=driver.find_element(By.XPATH,"//input[@placeholder='Username']")
#     username.send_keys("Admin")
#     username.clear()
#     assert username.get_attribute('value')=="",'field is not empty'

#***********************************************
# Multiple Input Validation
# Write a test case to:
# Enter username and password
# Verify both fields contain correct values

# def test_login_check(setup):
#
#     driver=setup
#     username=driver.find_element(By.XPATH,"//input[@placeholder='Username']")
#     username.send_keys("Admin")
#     pwd=driver.find_element(By.XPATH,"//input[@placeholder='Password']")
#     pwd.send_keys('admin123')
#     assert username.get_attribute('value')=="Admin",'username is incoorect'
#     assert pwd.get_attribute('value')=='admin123','pwd incorrect'

#*********************************************************

# . Page Refresh Test
# Write a test case to:
# Enter username
# Refresh page
# Verify field is empty after refresh

# def test_login_check(setup):
#
#     driver=setup
#     username=driver.find_element(By.XPATH,"//input[@placeholder='Username']")
#     username.send_keys("Admin")
#     time.sleep(2)
#     driver.refresh()
#     time.sleep(2)
#     username=driver.find_element(By.XPATH,"//input[@placeholder='Username']")
#     assert username.get_attribute('value')=="",'username contain something'

#***********************************************
# Button Presence Test
# Write a test case to:
# Verify login button is present on page
#
# def test_button(setup):
#     driver=setup
#     button=driver.find_element(By.XPATH,"//button[@type='submit']")
#     assert button.is_displayed,'button is not displayed'
#     assert button.is_enabled(),'button is not enabled'

#********************************

# . Disabled Field Check
# Write a test case to:
# Check if password field is enabled
#
# def test_pwd(setup):
#     driver=setup
#     pwd=driver.find_element(By.XPATH,"//input[@placeholder='Password']")
#     assert pwd.is_displayed(),"pwd is not displayed"
#     assert pwd.is_enabled(),'pwd is not enabled'

#***********************************************

# . Logo Visibility Test
# Write a test case to:
# Verify company logo is displayed on login page

# def test_logo(setup):
#     driver=setup
#     time.sleep(7)
#
#     logo=driver.find_element(By.XPATH,"//img[@alt='company-branding']")
#     assert logo.is_displayed(),'logo is not visible'


#*****************************************

# 8. Forgot Password Link Test
# Write a test case to:
# Click "Forgot Password"
# Verify navigation to reset page

# def test_pwd_forgot(setup):
#     driver=setup
#     pwd=driver.find_element(By.XPATH,"//*[@id='app']/div[1]/div/div[1]/div/div[2]/div[2]/form/div[4]/p")
#     pwd.click()
#     assert 'https://opensource-demo.orangehrmlive.com/web/index.php/auth/requestPasswordResetCode' in driver.current_url.lower(),'incorrect link'

#****************************************************
# 9. Keyboard Input Test
# Write a test case to:
# Enter username using send_keys()
# Append more text
# Verify full value
#
# def test_username(setup):
#     driver=setup
#     username=driver.find_element(By.XPATH,"//input[@placeholder='Username']")
#     username.send_keys("Admin")
#     username.send_keys('Kiran')
#     time.sleep(2)
#
#     assert username.get_attribute("value")=='Admin','check username'

#*****************************************

# 10. Empty Login Submission
# Write a test case to:
# Click login without entering data
# Verify validation message appears

# def test_login(setup):
#     driver=setup
#     button=driver.find_element(By.XPATH,"")
#     button.click()
#     error_msg=driver.text
#     assert error_msg == "The email address or mobile number you entered isn't connected to an account.",'incorrect'

#*******************************************

# Page Title Contains Check
# Write a test case to:
# Open login page
# Verify title contains "HRM"

# def test_title(setup):
#     driver=setup
#     time.sleep(2)
#
#     assert 'HRM' in driver.title
#***********************************************

# Username Field Display Check
# Write a test case to:
# Verify username input field is visible

# Password Field Type Validation
# Write a test case to:
# Verify password field type is "password"

# Login Button Attribute Check
# Write a test case to:
# Verify login button has attribute type="submit"



# def test_user(setup):
#     driver=setup
#     username=driver.find_element(By.XPATH,"//input[@placeholder='Username']")
#     assert username.is_displayed(),'username input field is NOT visible'
#     pwd=driver.find_element(By.XPATH,"//input[@placeholder='Password']")
#     assert pwd.get_attribute('type')=="password",'password field type is NOT "password"'
#     button=driver.find_element(By.XPATH,"//button[@type='submit']")
#     assert button.get_attribute('type')=='submit','login button has attribute type="submit"'
#*******************************************
# . Enter Special Characters
# Write a test case to:
# Enter @#$%^ in username field
# Verify value is entered correctly
#
# def test_username(setup):
#     driver=setup
#     username=driver.find_element(By.XPATH,"//input[@placeholder='Username']")
#     username.send_keys("which will help in automation like that questions last 5 days you are giving same example now change the questions")
#
#     assert username.get_attribute('value')=='which will help in automation like that questions last 5 days you are giving same example now change the questions","incorrect username"
#

#***********************************************
# 6. Maximum Input Length Test
# Write a test case to:
# Enter a long string (e.g., 50+ characters)
# Verify input field accepts it

# 7. Check Default Field State
# Write a test case to:
# Open page
# Verify username field is empty by default
#
# def test_username(setup):
#     driver=setup
#     time.sleep(2)
#     username=driver.find_element(By.XPATH,"//input[@placeholder='Username']")
#     pwd = driver.find_element(By.XPATH, "//input[@placeholder='Password']")
#     button = driver.find_element(By.XPATH, "//button[@type='submit']")
#     button.click()
#     error_msg=driver.find_element(By.XPATH,"// span[contains(text(), 'Required')]")
#     assert error_msg.is_displayed(),"error message"



# 8. Click Without Input (UI Behavior)
# Write a test case to:
# Click login button without entering anything
# Verify fields show validation (highlight/error)

# 9. Tab Navigation Test
#
# Write a test case to:
#
# Enter username
# Press TAB
# Verify cursor moves to password field
# 10. Page URL Exact Match
#
# Write a test case to:
#
# Open login page
# Verify URL is exactly correct (not contains)
#

# def test_url(setup):
#     driver=setup
#     time.sleep(2)
#     assert "https://opensource-demo.orangehrmlive.com/web/index.php/auth/login"==driver.current_url.lower(),'url incorrect'
#***********************************************

































