from PageObjects.Switch_to_Windows import window

class Test_003_Windows:

    def test_login(self,login):
        self.driver=login

        self.wi=window(self.driver)
        self.wi.Switchto()
        self.wi.WindowTab()
        self.wi.link_MultipleWindows()
        self.wi.BtnMultipleWindows()
        self.wi.handle_windows()
        assert True

