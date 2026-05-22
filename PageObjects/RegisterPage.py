import language
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC




class RegisterPage:
    text_firstName_XPATH="//input[@placeholder='First Name']"
    text_lastname_XPATH="//input[@placeholder='Last Name']"
    text_address_XPATH="//*[@id='basicBootstrapForm']/div[2]/div/textarea"
    text_email_XPATH="//input[@type='email']"
    text_phone_XPATH="//input[@type='tel']"
    checkbox_male_XPATH="//input[@value='Male']"
    checkbox_FeMale_XPATH = "//input[@value='FeMale']"
    checkbox_cricket_XPATH = "//input[@value='Cricket']"
    checkbox_movies_XPATH = "//input[@value='Movies']"
    checkbox_hockey_XPATH="//input[@value='Hockey']"
    dropdown_language_ID="msdd"

    dropdown_Skills_ID="Skills"
    select_countries_ID="countries"
    dropdown_SelectCountry_XPATH="//span[@role='combobox']"


    dropdown_Year_XPATH="//*[@placeholder='Year']"
    dropdown_month_XPATH="//*[@placeholder='Month']"
    dropdown_DAY_XPATH="//*[@placeholder='Day']"
    text_password_ID="firstpassword"
    text_ConfirmPassword_ID="secondpassword"
    button_submit_ID="submitbtn"

    def __init__(self,driver):
        self.driver=driver

    def setFirstName(self,fname):
        self.driver.find_element(By.XPATH,self.text_firstName_XPATH).send_keys(fname)

    def setLastName(self,lname):
        self.driver.find_element(By.XPATH,self.text_lastname_XPATH).send_keys(lname)

    def setaddress(self,address):
        self.driver.find_element(By.XPATH,self.text_address_XPATH).send_keys(address)

    def setEmail(self,email):
        self.driver.find_element(By.XPATH,self.text_email_XPATH).send_keys(email)

    def setphone(self,phone):
        self.driver.find_element(By.XPATH,self.text_phone_XPATH).send_keys(phone)

    def checkboxMale(self):
        element = WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located((By.XPATH, self.checkbox_male_XPATH))
        )
        self.driver.execute_script("arguments[0].click();", element)



    def checkboxFemale(self):
        self.driver.find_element(By.XPATH,self.checkbox_FeMale_XPATH).click()

    def checkboxCricket(self):
        self.driver.find_element(By.XPATH,self.checkbox_cricket_XPATH).click()

    def checkboxMovies(self):
        self.driver.find_element(By.XPATH,self.checkbox_movies_XPATH).click()

    def checkboxhockey(self):
        self.driver.find_element(By.XPATH,self.checkbox_hockey_XPATH).click()

    def selectLanguage(self,language):
        self.driver.find_element(By.ID,self.dropdown_language_ID).click()
        self.driver.find_element(By.XPATH, f"//a[text()='{language}']").click()

    def selectskills(self,skills):
        element=self.driver.find_element(By.ID,self.dropdown_Skills_ID)
        select=Select(element)
        select.select_by_visible_text(skills)

    def selectCountries(self):
        self.driver.find_element(By.ID,self.select_countries_ID)

    def dropdownSelectCountry(self, country):
        # click dropdown
        self.driver.find_element(By.XPATH, self.dropdown_SelectCountry_XPATH).click()

        # type in search box
        search_box = WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located((By.XPATH, "//input[@type='search']"))
        )
        search_box.send_keys(country)

        # select country
        option = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, f"//li[contains(text(),'{country}')]"))
        )
        option.click()

    def dropdownYear(self,year):
        element=self.driver.find_element(By.XPATH,self.dropdown_Year_XPATH)
        select=Select(element)
        select.select_by_visible_text(year)

    def dropdownMonth(self,month):
        element=self.driver.find_element(By.XPATH,self.dropdown_month_XPATH)
        select=Select(element)
        select.select_by_visible_text(month)

    def dropdownDay(self,day):
        element=self.driver.find_element(By.XPATH,self.dropdown_DAY_XPATH)
        select=Select(element)
        select.select_by_visible_text(day)

    def setpassword(self,password):
        self.driver.find_element(By.ID,self.text_password_ID).send_keys(password)

    def setConfirmPassword(self,Confpassword):
        self.driver.find_element(By.ID,self.text_ConfirmPassword_ID).send_keys(Confpassword)

    def buttonSubmit(self):
        self.driver.find_element(By.ID,self.button_submit_ID).click()
