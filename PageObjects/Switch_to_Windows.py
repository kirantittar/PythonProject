import time

from selenium.webdriver.common.by import By

class window:

    link_switchTo_LINK_TEXT='SwitchTo'
    link_windows_LINK_TEXT="Windows"
    link_MultipleWindows_LINK_TEXT="Open Seperate Multiple Windows"
    button_BtnMultipleWindows_XPATH="//button[@onclick='multiwindow()']"

    def __init__(self,driver):
        self.driver=driver

    def Switchto(self):
        self.driver.find_element(By.LINK_TEXT,self.link_switchTo_LINK_TEXT).click()

    def WindowTab(self):
        self.driver.find_element(By.LINK_TEXT,self.link_windows_LINK_TEXT).click()

    def link_MultipleWindows(self):
        self.driver.find_element(By.LINK_TEXT,self.link_MultipleWindows_LINK_TEXT).click()

    def BtnMultipleWindows(self):
        self.driver.find_element(By.XPATH,self.button_BtnMultipleWindows_XPATH).click()
        time.sleep(1)

    def handle_windows(self):
        window_ID=self.driver.window_handles
        print(window_ID)
        time.sleep(1)
        parent=self.driver.current_window_handle
        time.sleep(1)

        for i in window_ID:
            if i !=parent:
                self.driver.switch_to.window(i)
        time.sleep(1)


