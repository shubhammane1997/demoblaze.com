import random
import time
from selenium.webdriver.common.by import By
from Page_object.Sign_up import Customer_Signup_Page
from Utilities.excel_utility import ExcelUtility
from Utilities.logger import Log_Maker
from Utilities.read_properties import Read_Config
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoAlertPresentException



class Test_01_Signup_Page:
    signup_page_url = Read_Config.get_signup_page_url()
    username = Read_Config.get_username()
    password = Read_Config.get_password()
    logger = Log_Maker.log_gen()    # creating object of custom logger utilities

    excel_file = ".\\test_data\\user_credentials.xlsx"  # Path to Excel file
    sheet_name = "Sheet1"  # Name of the sheet



    def test_valid_signup_page(self,setup):
        # self.logger.info("********** test_valid_signup_page **********")
        self.driver = setup     # Launch the browser
        self.driver.get(self.signup_page_url)
        self.driver.maximize_window()

        # Fetching login data from Excel and adding status header
        signup_data = ExcelUtility.get_signup_data(self.excel_file,self.sheet_name)

        # Add status heading to Excel if not present
        ExcelUtility.add_header_if_absent(self.excel_file,self.sheet_name,"Username")
        ExcelUtility.add_header_if_absent(self.excel_file,self.sheet_name,"Password")
        ExcelUtility.add_header_if_absent(self.excel_file, self.sheet_name, "Signup Status")

        # List of sample names
        names = ["sony", "shubham", "rahul", "priya", "anita", "rohan"]

        # Choose a random name
        name = random.choice(names)

        # Generate random 3-digit number
        number = str(random.randint(100, 999))

        # Create username and password
        username1 = name + number
        password1 = name + "@" + number

        print("Generated Username:-", username1)
        print("Generated Password:-", password1)

        # creating sign up page object
        self.sp =  Customer_Signup_Page(self.driver)
        # Click "Sign up" to open modal
        self.sp.Click_signup_link_id()

        # Wait for the "Sign up" heading to be visible
        signup_heading_element = WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located((By.XPATH, '//h5[@id="signInModalLabel"]'))
        )
        # Verify page title
        signup_heading = self.driver.find_element(By.XPATH,'//h5[@id="signInModalLabel"]').text
        assert "Sign up" in signup_heading
        print("Found Successfully Signup page")

        # Enter generated credentials
        self.sp.Enter_textbox_username_xpath(username1)
        self.sp.Enter_textbox_password_xpath(password1)

        time.sleep(5)

        # Click on signup
        self.sp.Click_btn_signup_xpath()

        # Handle alert
        # Wait up to 10 seconds for the alert
        try:
            WebDriverWait(self.driver, 10).until(EC.alert_is_present())  # waits until alert is ready
            alert = self.driver.switch_to.alert
            print("Alert Text:-", alert.text)
            alert.accept()

            # Write new generated data to Excel
            row_index =2
            while ExcelUtility.row_count(self.excel_file, self.sheet_name) + 1:
                row_index +=1
            print(f"Writing to Excel at row {row_index}: Username={username1}, Password={password1}")
            ExcelUtility.write_data(self.excel_file, self.sheet_name, row_index, 1, username1)
            ExcelUtility.write_data(self.excel_file, self.sheet_name, row_index, 2, password1)
            ExcelUtility.write_data(self.excel_file, self.sheet_name, row_index, 3, "Signup successful")


        except TimeoutException:
            print("Alert did not appear within 10 seconds.")
        except NoAlertPresentException:
            print("Alert was not present when trying to switch.")



        self.driver.close()
