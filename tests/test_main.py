import pytest
from pages.loginPage import LoginPage
from pages.loginCollege import LoginCollege
from pages.passwordUpdate import PasswordUpdatePage
from pages.dasboardPage import DashboardPage
from pages.selectPage import SelectPage
from utilites.ExcelData import ExcelData
class Test_E2Escenierio1:

    def test_fristScript(self, page):
        login_page = LoginPage(page)
        login_college = LoginCollege(page)
        update_password = PasswordUpdatePage(page)
        dashboard_page = DashboardPage(page)
        select_page = SelectPage(page)
        excel_data = ExcelData()
        rows = excel_data.getRowCount(
            "testData/IIOT.xlsx",
            "Worksheet"
        )

        for row in range(2, rows + 1):
            username = excel_data.getCellData(
                "testData/IIOT.xlsx",
                "Worksheet",
                row,
                1
            )

            password = excel_data.getCellData(
                "testData/IIOT.xlsx",
                "Worksheet",
                row,
                2
            )
            up_username = excel_data.getCellData(
                "testData/IIOT.xlsx",
                "Worksheet",
                row,
                1
            )
            up_password = excel_data.getCellData(
                "testData/IIOT.xlsx",
                "Worksheet",
                row,
                2
            )
            login_page.login_to_application()
            login_college.login_college(username,password)
            update_password.update_password(up_username,up_password)
            dashboard_page.navigate_to_feedback_page()
            select_page.select_teacher_and_subject()
            select_page.logout()