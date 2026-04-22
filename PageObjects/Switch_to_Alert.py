from selenium.webdriver.common.by import By


class alert:

    link_SwitchButton_LINK_TEXT="SwitchTo"
    link_Alert_LINK_TEXT="Alerts"
    Button_AlertBox_XPATH="//*[@id='OKTab']/button"


    def __init__(self,driver):
        self.driver=driver

    def ClickSwitch_to(self):
        self.driver.find_element(By.LINK_TEXT,self.link_SwitchButton_LINK_TEXT).click()

    def ClickAlert(self):
        self.driver.find_element(By.LINK_TEXT,self.link_Alert_LINK_TEXT).click()

    def buttonAlertBox(self):
        self.driver.find_element(By.XPATH,self.Button_AlertBox_XPATH).click()

    def handle_alert(self):
        alert=self.driver.switch_to.alert
        print(alert.text)
        alert.accept()



