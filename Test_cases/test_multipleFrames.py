from PageObjects.Switch_to_multipleFrames import SwitchToMultipleFrames


class Test_004_Multipleframes:

    def test_SwitchToMultipleFrames(self,login):
        self.driver=login

        self.fr=SwitchToMultipleFrames(self.driver)
        self.fr.Click_SwitchTo()
        self.fr.Click_frames()
        self.fr.click_FrameinFrames()
        self.fr.handle_frames()
        self.fr.EmptyBox('ki..ki..Kiran')
        assert True








