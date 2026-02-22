from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from utils.logger import get_logger

log = get_logger()


class OpenRolesPage(BasePage):
    SOFTWARE_DEV_TITLE = (By.XPATH, "//h3[normalize-space()='Software Development']")
    SOFTWARE_DEV_OPEN_POSITIONS = (
        By.CSS_SELECTOR,
        "a[href*='jobs.lever.co/insiderone'][href*='team=Software%20Development']",
    )

    def verify_software_dev_block(self):
        log.info("STEP 7 | Verify 'Software Development' block is visible")
        assert self.is_visible(self.SOFTWARE_DEV_TITLE), "Software Development block not visible"
        return self

    def click_open_positions(self):
        log.info("STEP 8 | Click 'Open Positions' -> Lever jobs page")
        self.scroll_into_view(self.SOFTWARE_DEV_OPEN_POSITIONS)
        self.safe_click(self.SOFTWARE_DEV_OPEN_POSITIONS)
        return self