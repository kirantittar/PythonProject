from PageObjects.LoginPage import LoginPage
from Utilities.Readproperties import ReadConfig
from PageObjects.Switch_to_Alert import alert


class Test_002_Alert:

    def test_alert(self,login):
        self.driver=login

        self.al=alert(self.driver)
        self.al.ClickSwitch_to()
        self.al.ClickAlert()
        self.al.buttonAlertBox()
        self.al.handle_alert()
        assert True


