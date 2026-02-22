from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import ElementClickInterceptedException, TimeoutException


class BasePage:
    DEFAULT_TIMEOUT = 15

    def __init__(self, driver, timeout: int = DEFAULT_TIMEOUT):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def click(self, locator):
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def safe_click(self, locator):
        el = self.scroll_into_view(locator)
        try:
            self.click(locator)
        except ElementClickInterceptedException:
            self.driver.execute_script("arguments[0].click();", el)

    def is_visible(self, locator) -> bool:
        return self.wait.until(EC.visibility_of_element_located(locator)) is not None

    def scroll_into_view(self, locator):
        el = self.wait.until(EC.presence_of_element_located(locator))
        self.driver.execute_script("arguments[0].scrollIntoView({block:'center'});", el)
        return el

    def wait_invisible(self, locator, timeout: int = 8) -> bool:
        try:
            WebDriverWait(self.driver, timeout).until(EC.invisibility_of_element_located(locator))
            return True
        except TimeoutException:
            return False