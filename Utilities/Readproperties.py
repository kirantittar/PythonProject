import configparser

config=configparser.RawConfigParser()
config.read(".\\Configurations/Config.ini")

class ReadConfig:
    @staticmethod
    def getApplicationURL():
        url=config.get("common login info","baseURL")
        return url

    @staticmethod
    def getUsername():
        username=config.get("common login info","username")
        return username

    @staticmethod
    def getPassword():
        password=config.get("common login info","password")
        return password
