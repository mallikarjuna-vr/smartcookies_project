
from playwright.sync_api import Page, expect

class LoginPage:
    def __init__(self, page: Page):
        self.page = page
        self.frist_login_as = page.get_by_role("link", name="Login As")
        self.click_student = page.get_by_role("button", name="Student")

    def login_to_application(self):
        try:
            self.frist_login_as.click()
            self.click_student.click()
        except:
            print("Login failed, please check your credentials and try again.")
