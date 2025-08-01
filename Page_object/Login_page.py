from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class Customer_Login_Page:

# **************************** Writing Paths to locate elements ****************************#
    click_on_login_link_xpath = '//a[@id="login2"]'
    enter_user_name_xpath = '//input[@id="loginusername"]'
    enter_password_xpath = '//input[@id="loginpassword"]'
    click_on_login_button = '//button[@onclick="logIn()"]'

    def __init__(self,driver):      # initialize constructor
        self.driver = driver         # self:- variable belongs to the class

    # **************************** Writing Action Methods ****************************#

    def Click_on_login_link_xpath(self):
        # Wait until the login button is clickable before clicking
        WebDriverWait(self.driver,10).until(
            EC.element_to_be_clickable((By.ID,self.click_on_login_link_xpath))
        )
        self.driver.find_element(By.ID,self.click_on_login_link_xpath).click()
    def Enter_user_name_xpath(self,username):
        # Wait until the username field is visible before interacting
        WebDriverWait(self.driver,10).until(
            EC.visibility_of_element_located((By.XPATH,self.enter_user_name_xpath))
        )
        username_field = self.driver.find_element(By.XPATH,self.enter_user_name_xpath)
        username_field.clear()  # Clear any pre-existing text
        username_field.send_keys(username)    # Enter the username

    def Enter_password_xpath(self,password):
        # Wait until the username field is visible before interacting
        WebDriverWait(self.driver,10).until(
            EC.visibility_of_element_located((By.XPATH,self.enter_password_xpath))
        )
        password_field = self.driver.find_element(By.XPATH,self.enter_password_xpath)
        password_field.clear()      # Clear any pre-existing text
        password_field.send_keys(password)       # Enter the username

    def Click_on_login_button(self):
        # Wait until the username field is visible before interacting
        WebDriverWait(self.driver,10).until(
            EC.element_to_be_clickable((By.XPATH,self.click_on_login_button))
        )
        self.driver.find_element(By.XPATH,self.click_on_login_button).click()