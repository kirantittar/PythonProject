from PageObjects.PageTables import table
from Utilities.Readproperties import ReadConfig

class Test_table:

    def test_table(self,login):
        self.driver=login

        self.ta=table(self.driver)
        self.ta.TotalNoOfRows()
        self.ta.TotalNoOfCols()
        self.ta.AllData()
        assert True









