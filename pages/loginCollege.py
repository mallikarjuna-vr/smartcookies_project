from playwright.sync_api import Page, expect



class LoginCollege:
    def __init__(self, page: Page):
        self.page = page
        self.select_option = page.get_by_label("Login With")
        self.select_user = page.get_by_role("textbox", name="PRN / EmployeeID")
        self.college_id = page.get_by_role("textbox", name="Institute ID / Organization ID")
        self.password = page.get_by_role("textbox", name="Password")
        self.login_button = page.get_by_role("button", name="Login", exact=True)
        self.accept = page.get_by_role("link", name="Accept")

    def login_college(self , username, password):
        try:
            self.select_option.select_option("EmployeeID")
            self.select_user.fill(username)
            self.college_id.fill("1-4878661")
            self.password.fill(password)
            self.login_button.click()
            self.accept.click()

        except:
            print("Login failed, please check your credentials and try again.")