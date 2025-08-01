import openpyxl
from openpyxl import load_workbook  # direct import from openpyxl
from openpyxl.cell import cell


class ExcelUtility:

    @staticmethod
    def get_signup_data(file_path, sheet_name):
        workbook = openpyxl.load_workbook(file_path)
        sheet = workbook[sheet_name]
        data = []

        for row in range(2, sheet.max_row + 1):  # Skip the header row
            username = sheet.cell(row=row, column=1).value
            password = sheet.cell(row=row, column=2).value

            # Ensure the username and password are not empty or None
            if username and password:
                data.append((username, password))

        workbook.close()  # Ensure the workbook is closed
        return data

    @staticmethod
    def get_login_data(file_path, sheet_name):
        workbook = openpyxl.load_workbook(file_path)
        sheet = workbook[sheet_name]
        data = []

        for row in range(2, sheet.max_row + 1):  # Skip the header row
            username = sheet.cell(row=row, column=1).value
            password = sheet.cell(row=row, column=2).value

            # Ensure the username and password are not empty or None
            if username and password:
                data.append((username, password))

        workbook.close()  # Ensure the workbook is closed
        return data

    @staticmethod
    def write_status(file_path, sheet_name, row_index, status):
        wb = openpyxl.load_workbook(file_path)
        sheet = wb[sheet_name]

        # Assuming status is written in the third column
        status_column = 3
        sheet.cell(row=row_index, column=status_column).value = status

        wb.save(file_path)
        wb.close()

    @staticmethod
    def add_header_if_absent(file_path, sheet_name, header_name):
        import openpyxl
        from openpyxl.styles import Font
        wb = openpyxl.load_workbook(file_path)
        sheet = wb[sheet_name]

        # Define fixed column positions for specific headers
        header_positions = {
            "Username": 1,  # Column A
            "Password": 2,  # Column B
            "Signup Status": 3, # Column C
            "Login Status": 4
        }

        if header_name in header_positions:
            col = header_positions[header_name]
            if sheet.cell(row=1, column=col).value != header_name:
                sheet.cell(row=1, column=col).value = header_name
                cell.font = Font(bold=True)  # Make the header bold
                print(f"Header '{header_name}' added to column {col} in bold")
            else:
                print(f"Header '{header_name}' already present at column {col}")
        else:
            print(f"Header '{header_name}' does not have a fixed column mapping.")

        wb.save(file_path)
        wb.close()

    @staticmethod
    def read_excel(file_path, sheet_name):
        """Read data from the given Excel file and sheet."""
        workbook = load_workbook(file_path)
        sheet = workbook[sheet_name]
        data = []

        for row in sheet.iter_rows(values_only=True):
            data.append(row)

        workbook.close()
        return data

    @staticmethod
    def write_data(file_path, sheet_name, row, col, value):
        """Write specific cell data to the Excel file."""
        workbook = load_workbook(file_path)
        sheet = workbook[sheet_name]
        sheet.cell(row=row, column=col).value = value
        workbook.save(file_path)  # Must save before closing
        workbook.close()

    @staticmethod
    def row_count(file_path, sheet_name):
        workbook = load_workbook(file_path)
        sheet = workbook[sheet_name]
        row_count = sheet.max_row
        workbook.close()
        return row_count

    @staticmethod
    def column_count(file_path, sheet_name):
        workbook = load_workbook(file_path)
        sheet = workbook[sheet_name]
        return sheet.max_column  # Returns the total number of columns

    @staticmethod
    def read_data(file_path, sheet_name, row, col):
        """Read specific cell data from the Excel file."""
        workbook = load_workbook(file_path)
        sheet = workbook[sheet_name]
        value = sheet.cell(row=row, column=col).value
        workbook.close()
        return value

    @staticmethod
    def write_data(file_path, sheet_name, row, col, value):
        """Write specific cell data to the Excel file."""
        workbook = load_workbook(file_path)
        sheet = workbook[sheet_name]
        sheet.cell(row=row, column=col).value = value
        workbook.save(file_path)
        workbook.close()


class XLutils:
    pass