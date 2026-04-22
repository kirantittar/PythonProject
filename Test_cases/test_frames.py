from PageObjects.Switch_to_Frames import frames
from Utilities.Readproperties import ReadConfig
import time

class Test_003_Frames:

    def test_frames(self,login):
        self.driver=login

        self.fr=frames(self.driver)
        self.fr.btnSwitchTo()
        self.fr.frames()
        self.fr.handle_frames()
        self.fr.EmptyBox('kiran')
        time.sleep(1)
        self.fr.switchBack()
        assert True

