from Page_object.Login_page import Customer_Login_Page
from Utilities.excel_utility import ExcelUtility
from Utilities.logger import Log_Maker
from Utilities.read_properties import Read_Config


class Test_02_Login_Page:
    login_page_url = Read_Config.get_login_page_url()
    logger = Log_Maker.log_gen()        # creating object of custom logger utilities

    excel_file = ".\\test_data\\user_credentials.xlsx"  # Path to Excel file
    sheet_name = "Sheet1"  # Name of the sheet


    def test_valid_login_page(self,setup):
        self.logger.info("********** Test Valid Login page **********")
        self.driver = setup      # Launch the browser
        self.driver.get(self.login_page_url)
        self.driver.maximize_window()

        # Fetching login data from Excel and adding status header
        login_data = ExcelUtility.get_login_data(self.excel_file,self.sheet_name)

        # Add status heading to Excel if not present
        ExcelUtility.add_header_if_absent(self.excel_file,self.sheet_name,"Login Status")

        for row_index,(username,password) in  enumerate(login_data,start=2):
            self.logger.info(f"Testing login with username:{username}")
            self.logger.info(f"Testing login with password:{password}")
            self.lp =Customer_Login_Page(self.driver)   # Create Login_Page object

            try:
                # call method for login
                self.lp.Click_on_login_link_xpath()
                self.lp.Enter_user_name_xpath(username)
                self.lp.Enter_password_xpath(password)
                self.lp.Click_on_login_button()

                actual_title = self.driver.title
                expected_title = "STORE"

                if actual_title == expected_title:
                    self.logger.info(f"Login successful with username:{username}")
                    print(f"Login successful for username:{username}")
                    self.driver.save_screenshot(".\\screenshots\\login_successful.png")
                    ExcelUtility.write_status(self.excel_file,self.sheet_name,row_index,"Login Successful")
                else:
                    self.logger.warning(f"Login failed with username:{username}")
                    print(f"Login failed for username:{username}")
                    self.driver.save_screenshot(".\\sreenshots\\login_field.png")
                    ExcelUtility.write_status(self.excel_file, self.sheet_name, row_index, "Login Failed")
            except Exception as e :
                self.logger.error(f"Error during login for username {username}: {str(e)}")
                self.driver.save_screenshot(f".\\screenshots\\error_{username}.png")
                ExcelUtility.write_status(self.excel_file, self.sheet_name, row_index, "Error Occurred")
                continue

        self.driver.quit()