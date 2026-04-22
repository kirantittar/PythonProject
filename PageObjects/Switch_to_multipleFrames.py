from selenium.webdriver.common.by import By


class SwitchToMultipleFrames:

    link_switchTo_LINK_TEXT="SwitchTo"
    link_frames_LINK_TEXT="Frames"
    link_FrameinFrames_LINK_TEXT="Iframe with in an Iframe"
    text_EmptyBox_XPATH="//input[@type='text']"
    outer_frame_element="//*[@src='MultipleFrames.html']"
    inner_frame_element="//*[@src='SingleFrame.html']"

    def __init__(self,driver):
        self.driver=driver

    def Click_SwitchTo(self):
        self.driver.find_element(By.LINK_TEXT,self.link_switchTo_LINK_TEXT).click()

    def Click_frames(self):
        self.driver.find_element(By.LINK_TEXT,self.link_frames_LINK_TEXT).click()

    def click_FrameinFrames(self):
        self.driver.find_element(By.LINK_TEXT,self.link_FrameinFrames_LINK_TEXT).click()

    def handle_frames(self):
        outer_frame=self.driver.find_element(By.XPATH,self.outer_frame_element)
        self.driver.switch_to.frame(outer_frame)

        inner_frame=self.driver.find_element(By.XPATH,self.inner_frame_element)
        self.driver.switch_to.frame(inner_frame)

    def EmptyBox(self,box):
        element=self.driver.find_element(By.XPATH,self.text_EmptyBox_XPATH)
        element.send_keys(box)

        entered_text=element.get_attribute('value')
        print(entered_text)

    def SwitchBack(self):
        self.driver.switch_to.default_content()






