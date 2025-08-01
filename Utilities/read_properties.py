import configparser

config = configparser.RawConfigParser()
config.read(".\\configration\\config.ini")      # read the information into the config.ini file

class Read_Config:
    @staticmethod
    def get_signup_page_url():  #section                    # value
        url = config.get('demoblaze login info','signup_page_url')
        return url

    @staticmethod
    def get_login_page_url():
        url1 = config.get('demoblaze login info','login_page_url')
        return url1

    @staticmethod
    def get_username():
        username = config.get('demoblaze login info','username')
        return username

    @staticmethod
    def get_password():
        password = config.get('demoblaze login info','password')
        return password