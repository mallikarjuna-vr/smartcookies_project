
from playwright.sync_api import Page, expect



class SelectPage:
    def __init__(self, page: Page):
        self.page = page
        self.select_teacher = page.get_by_role("textbox", name="------------Choose Teacher")
        self.select_punneth = page.get_by_role("option", name="PUNEETH S")
        self.choose_subject = page.get_by_role("textbox", name="Choose subject")
        self.choose_cn = page.get_by_role("option", name="Industrial Internet Of Things (BEC613D)")
        self.star1 = page.locator("#row-1").get_by_title("Excellent")
        self.star2 = page.locator("#row-2").get_by_title("Excellent")
        self.star3 = page.locator("#row-4").get_by_title("Excellent")
        self.star4 = page.locator("#row-5").get_by_title("Excellent")
        self.star5 = page.locator("#row-6").get_by_title("Excellent")

        self.star6 = page.locator("#i5-7")
        self.star7 = page.locator("#i5-8")
        self.star8 = page.locator("#i5-10")
        self.star9 = page.locator("#i5-11")
        self.star10 = page.locator("#i5-12")
        self.star11 = page.locator("#i5-13")
        self.star12 = page.locator("#i5-14")
        self.ok = page.once("dialog", lambda dialog: dialog.dismiss())
        self.submit = page.get_by_role("button", name="submit")
    def select_teacher_and_subject(self):
        try:
            self.select_teacher.click()
            self.select_punneth.click()
            self.choose_subject.click()
            self.choose_cn.click()
            self.star1.click()
            self.star2.click()
            self.star3.click()
            self.star4.click()
            self.star5.click()
            self.star6.click()
            self.star7.click()
            self.star8.click()
            self.star9.click()
            self.star10.click()
            self.star11.click()
            self.star12.click()
            self.ok
            self.submit.click()

        except:
            print("Failed to select teacher and subject.")

    def logout(self):
        try:
            self.page.locator('//li[@class="dropdown topbar-user"]').click()
            self.page.get_by_role("link", name=" Log Out").click()

        except:
            print("Failed to logout.")
