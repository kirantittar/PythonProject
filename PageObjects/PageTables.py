from selenium.webdriver.common.by import By
#https://testautomationpractice.blogspot.com/ for practice use this web side


class table:

    StaticTable_ID="HTML1"
    Total_Rows_XPATH="//table[@name='BookTable']//tr"
    total_Col_XPATH="//table[@name='BookTable']//tr[1]/th"

    def __init__(self,driver):
        self.driver=driver

    def TotalNoOfRows(self):
        TotalNoOfRows=self.driver.find_elements(By.XPATH,self.Total_Rows_XPATH)
        print(len(TotalNoOfRows))
        return len(TotalNoOfRows)

    def TotalNoOfCols(self):
        TotalNoOfCols=self.driver.find_elements(By.XPATH,self.total_Col_XPATH)
        print(len(TotalNoOfCols))
        return len(TotalNoOfCols)

    def AllData(self):
        rows=self.TotalNoOfRows()
        cols=self.TotalNoOfCols()
        for r in range(2, rows + 1):
            for c in range(1,cols + 1):
                data=self.driver.find_element(By.XPATH,"//table[@name='BookTable']//tr["+str(r)+"]/td["+str(c)+"]").text
                print(data,end="                              ")
            print()




