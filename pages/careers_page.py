from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from utils.logger import get_logger

log = get_logger()


class CareersPage(BasePage):
    EXPLORE_OPEN_ROLES_BTN = (By.CSS_SELECTOR, "a[href='#open-roles']")

    def verify_careers(self):
        log.info("STEP 5 | Verify Careers page has 'Explore open roles'")
        assert self.is_visible(self.EXPLORE_OPEN_ROLES_BTN), "Explore open roles button not visible"
        return self

    def click_explore_open_roles(self):
        log.info("STEP 6 | Click 'Explore open roles'")
        self.safe_click(self.EXPLORE_OPEN_ROLES_BTN)
        return self