from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class Customer_Signup_Page:

    # **************************** Writing Paths to locate elements ****************************#
    click_signup_link_id = "signin2"
    enter_textbox_username_xpath = '//input[@id="sign-username"]'
    enter_textbox_password_xpath = '//input[@id="sign-password"]'
    click_btn_signup_xpath = '//button[@onclick="register()"]'

    def __init__(self,driver):       # initializing constructor
        self.driver = driver         # self:- variable belongs to the class

        # **************************** Writing Action Methods ****************************#

    def Click_signup_link_id(self):
        # Wait until the login button is clickable before clicking
        WebDriverWait(self.driver,10).until(
            EC.element_to_be_clickable((By.ID,self.click_signup_link_id))
        )
        self.driver.find_element(By.ID,self.click_signup_link_id).click()

    def Enter_textbox_username_xpath(self,username):
        # Wait until the username field is visible before interacting
        WebDriverWait(self.driver,10).until(
            EC.visibility_of_element_located((By.XPATH,self.enter_textbox_username_xpath))
        )
        username_field = self.driver.find_element(By.XPATH,self.enter_textbox_username_xpath)
        username_field.clear()  # Clear any pre-existing text
        username_field.send_keys(username)    # Enter the username

    def Enter_textbox_password_xpath(self,password):
        # wait until the password field is visible before interacting
        WebDriverWait(self.driver,10).until(
            EC.visibility_of_element_located((By.XPATH,self.enter_textbox_password_xpath))
        )
        password_field = self.driver.find_element(By.XPATH,self.enter_textbox_password_xpath)
        password_field.clear()   # Clear any pre-existing text
        password_field.send_keys(password)      # Enter the password

    def Click_btn_signup_xpath(self):
        # Wait until the signup button is visible before interacting
        WebDriverWait(self.driver,10).until(
            EC.element_to_be_clickable((By.XPATH,self.click_btn_signup_xpath))
        )
        self.driver.find_element(By.XPATH,self.click_btn_signup_xpath).click()