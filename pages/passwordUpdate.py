
from playwright.sync_api import Page, expect
from selenium.webdriver.common.devtools.v145.fetch import continue_request


class PasswordUpdatePage:
    def __init__(self, page: Page):
        self.page = page
        self.click1 = page.get_by_role("textbox", name="Please enter new password")
        self.newpassword = page.get_by_role("textbox", name="Please enter new password")
        self.click2 = page.get_by_role("textbox", name="Please re-enter new password")

        self.confirm_password = page.get_by_role("textbox", name="Please re-enter new password")

        self.update_button = page.get_by_role("button", name="Update")
    def update_password(self,up_username, up_password):
        try:
            self.click1.click()
            self.newpassword.fill(up_username)

            self.click2.click()
            self.confirm_password.fill(up_password)

            self.update_button.click()
        except:
            continue_request("Failed to update password, please check your inputs and try again")