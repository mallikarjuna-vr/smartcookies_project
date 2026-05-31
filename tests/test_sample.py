
import re
from playwright.sync_api import Playwright, sync_playwright, expect


def run(playwright: Playwright) -> None:
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://smartcookie.in/Welcome")
    page.get_by_role("link", name="Login As").click()
    page.get_by_role("button", name="Student").click()
    page.get_by_label("Login With").select_option("EmployeeID")
    page.get_by_role("textbox", name="PRN / EmployeeID").click()
    page.get_by_role("textbox", name="PRN / EmployeeID").press("CapsLock")
    page.get_by_role("textbox", name="PRN / EmployeeID").fill("4NI23EC025")
    page.get_by_role("textbox", name="Institute ID / Organization ID").click()
    page.get_by_role("textbox", name="Institute ID / Organization ID").fill("1-4878661")
    page.get_by_role("textbox", name="Password").click()
    page.get_by_role("textbox", name="Password").fill("4NI23EC025")
    page.get_by_role("button", name="Login", exact=True).click()
    page.get_by_role("link", name="Accept").click()
    page.get_by_role("textbox", name="Please enter new password").click()
    page.get_by_role("textbox", name="Please enter new password").fill("4NI23EC025")
    page.get_by_role("textbox", name="Please re-enter new password").click()
    page.get_by_role("textbox", name="Please re-enter new password").fill("4NI23EC025")
    page.get_by_role("button", name="Update").click()
    page.get_by_role("link", name=" AICTE Feedback").click()
    page.get_by_role("textbox", name="------------Choose Teacher").click()
    page.get_by_role("option", name="PUNEETH S").click()
    page.get_by_role("textbox", name="Choose subject").click()
    page.get_by_role("option", name="Computer Networks (BEC601)").click()
    page.locator("#row-1").get_by_title("Excellent").click()
    page.locator("#row-2").get_by_title("Excellent").click()
    page.locator("tr:nth-child(6) > .rating_width").click()
    page.locator("#row-4").get_by_title("Excellent").click()
    page.locator("#row-5").get_by_title("Excellent").click()
    page.locator("#row-6").get_by_title("Excellent").click()
    page.locator("#i5-7").click()
    page.locator("#i5-8").click()
    page.locator("#i5-10").click()
    page.locator("#i5-11").click()
    page.locator("#i5-12").click()
    page.locator("#i5-13").click()
    page.locator("#i5-14").click()
    page.once("dialog", lambda dialog: dialog.dismiss())
    page.get_by_role("button", name="submit").click()
    page.get_by_role("link", name="Deeraj Saini").click()
    page.get_by_role("link", name=" Log Out").click()

    # ---------------------
    context.close()
    browser.close()


with sync_playwright() as playwright:
    run(playwright)