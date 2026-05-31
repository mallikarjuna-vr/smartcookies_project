from pages.loginPage import LoginPage
from pages.loginCollege import LoginCollege
from pages.dasboardPage import DashboardPage
from pages.selectPage import SelectPage
from utilites.ExcelData import ExcelData

def test_main(page):
    login_page = LoginPage(page)
    login_college = LoginCollege(page)
    dashboard_page = DashboardPage(page)
    select_page = SelectPage(page)
    excel_data = ExcelData()
    username = excel_data.getCellData("testData/userInfo.xlsx", "Sheet1", 2, 1)
    password = excel_data.getCellData("testData/userInfo.xlsx", "Sheet1", 2, 2)

    login_page.login_to_application()
    login_college.login_college(username,password)

    dashboard_page.navigate_to_feedback_page()
    select_page.select_teacher_and_subject()