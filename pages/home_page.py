from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from utils.logger import get_logger

log = get_logger()


class HomePage(BasePage):
    H1_MAIN = (By.XPATH, "//h1[contains(., 'Be unstoppable')]")
    COOKIE_ACCEPT_ALL = (By.ID, "wt-cli-accept-all-btn")

    # Cookie bar overlay (click'i engelleyen)
    COOKIE_BAR = (By.CSS_SELECTOR, "div.cli-bar-container")

    WERE_HIRING = (By.CSS_SELECTOR, "a[href='/careers/'][data-text=\"We're hiring\"]")

    def open(self, url: str):
        log.info(f"STEP 1 | Open homepage: {url}")
        self.driver.get(url)
        return self

    def verify_home(self):
        log.info("STEP 2 | Verify homepage H1 is visible")
        assert self.is_visible(self.H1_MAIN), "Homepage H1 not visible"
        return self

    def accept_cookies_if_present(self):
        log.info("STEP 3 | Accept cookies if banner exists")
        try:
            self.safe_click(self.COOKIE_ACCEPT_ALL)
            log.info("...cookies accepted, waiting banner to disappear")

            disappeared = self.wait_invisible(self.COOKIE_BAR, timeout=10)
            if not disappeared:
                # Bazen DOM'da kalıyor gibi davranır; ESC ile kapatmayı dene
                try:
                    self.driver.switch_to.active_element.send_keys("\ue00c")  # ESC
                except Exception:
                    pass

            log.info("...cookie banner cleared")
        except Exception:
            log.info("...cookie banner not shown or already closed (skip)")
        return self

    def go_to_careers(self):
        log.info("STEP 4 | Click 'We're hiring' -> Careers page (safe click)")
        self.safe_click(self.WERE_HIRING)
        return