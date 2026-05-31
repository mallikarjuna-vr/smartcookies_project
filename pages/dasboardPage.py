from playwright.sync_api import Page, expect



class DashboardPage:
    def __init__(self, page: Page):
        self.page = page
        self.select_feedback = page.get_by_role("link", name=" AICTE Feedback")
    def navigate_to_feedback_page(self):
        try:
            self.select_feedback.click()

        except:
            print("Failed to navigate to feedback page.")