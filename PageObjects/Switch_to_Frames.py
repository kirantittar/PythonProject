from selenium.webdriver.common.by import By


class frames:

    link_SwitchTo_LINK_TEXT="SwitchTo"
    link_frames_LINK_TEXT="Frames"
    text_EmptyBox_XPATH="//input[@type='text']"




    def __init__(self,driver):
        self.driver=driver

    def btnSwitchTo(self):
        self.driver.find_element(By.LINK_TEXT,self.link_SwitchTo_LINK_TEXT).click()

    def frames(self):
        self.driver.find_element(By.LINK_TEXT,self.link_frames_LINK_TEXT).click()

    def handle_frames(self):
        self.driver.switch_to.frame("SingleFrame")

    def EmptyBox(self,box):
        element=self.driver.find_element(By.XPATH,self.text_EmptyBox_XPATH)
        element.send_keys(box)

        entered_text=element.get_attribute('value')
        print(entered_text)

    def switchBack(self):
        self.driver.switch_to.default_content()






