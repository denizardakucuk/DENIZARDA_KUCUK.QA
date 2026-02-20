from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains

from utils.logger import get_logger
from pages.base_page import BasePage

log = get_logger()


class JobsPage(BasePage):
    # Filters
    LOCATION_FILTER_BTN = (By.XPATH, "//div[contains(@class,'filter-button') and normalize-space()='Location']")
    TEAM_FILTER_WRAPPER = (By.CSS_SELECTOR, "div[aria-label^='Filter by Team']")

    LOCATION_ISTANBUL_TR = (
        By.XPATH,
        "//div[contains(@class,'filter-popup') and contains(@style,'display: block')]"
        "//a[contains(@class,'category-link') and normalize-space()='Istanbul, Turkiye']"
    )
    TEAM_QA = (
        By.XPATH,
        "//div[contains(@class,'filter-popup') and contains(@style,'display: block')]"
        "//a[contains(@class,'category-link') and normalize-space()='Quality Assurance']"
    )

    # Listings
    POSTINGS_WRAPPER = (By.CSS_SELECTOR, "div.postings-wrapper")
    POSTING_CARDS = (By.CSS_SELECTOR, "div.postings-wrapper div.posting")
    POSTING_LOCATION = (By.CSS_SELECTOR, "span.posting-category.location")
    POSTING_NAME = (By.CSS_SELECTOR, "h5[data-qa='posting-name']")
    POSTING_APPLY_LIST = (By.CSS_SELECTOR, "div.posting-apply a.posting-btn-submit")  # listede görünen Apply

    # Posting detail page
    APPLY_FOR_THIS_JOB = (By.CSS_SELECTOR, "a.postings-btn.template-btn-submit[href$='/apply']")
    # /apply form page
    APPLICATION_FORM_CONTAINER = (By.CSS_SELECTOR, "div.section.page-centered.application-form")
    SUBMIT_YOUR_APPLICATION_H4 = (By.XPATH, "//div[contains(@class,'application-form')]//h4[normalize-space()='Submit your application']")

    def wait_page_ready(self):
        log.info("STEP 10 | Wait jobs page postings wrapper visible")
        assert self.is_visible(self.POSTINGS_WRAPPER), "Postings wrapper not visible"
        return self

    def select_location_istanbul(self):
        log.info("STEP 11 | Open Location filter")
        self.safe_click(self.LOCATION_FILTER_BTN)

        log.info("STEP 12 | Select Location: Istanbul, Turkiye")
        self.wait.until(EC.element_to_be_clickable(self.LOCATION_ISTANBUL_TR)).click()
        self.wait.until(EC.visibility_of_element_located(self.POSTINGS_WRAPPER))
        return self

    def select_team_quality_assurance(self):
        log.info("STEP 13 | Open Team filter")
        self.safe_click(self.TEAM_FILTER_WRAPPER)

        log.info("STEP 14 | Select Team: Quality Assurance")
        self.wait.until(EC.element_to_be_clickable(self.TEAM_QA)).click()
        self.wait.until(EC.visibility_of_element_located(self.POSTINGS_WRAPPER))
        return self

    def verify_all_jobs_match(self):
        log.info("STEP 15 | Verify job list is displayed")
        cards = self.wait.until(lambda d: d.find_elements(*self.POSTING_CARDS))
        assert len(cards) > 0, "No job postings found after filtering"

        log.info(f"STEP 16 | Verify all {len(cards)} postings include Location='Istanbul, Turkiye' (case-insensitive)")
        expected_loc = "istanbul, turkiye"

        for i, card in enumerate(cards, start=1):
            loc_text = card.find_element(*self.POSTING_LOCATION).text.strip()
            assert expected_loc in loc_text.lower(), f"[Posting {i}] Location mismatch: {loc_text}"

            title = card.find_element(*self.POSTING_NAME).text.strip()
            title_l = title.lower()
            assert ("qa" in title_l) or ("quality" in title_l), f"[Posting {i}] Title does not look QA-related: {title}"

        log.info("STEP 17 | Verify URL contains team=Quality%20Assurance")
        url = self.driver.current_url
        assert ("team=Quality%20Assurance" in url) or ("team=Quality+Assurance" in url), f"Team filter not applied in URL: {url}"
        return self

    def open_each_listing_apply_then_open_form_in_new_tab(self, max_tabs=10):
        """
        Her ilan için:
        1) Liste sayfasındaki Apply linkini CTRL+Click ile yeni tabda aç
        2) Açılan posting detail sayfasında 'Apply for this job' butonuna tıkla
        3) /apply sayfasında 'Submit your application' formunu doğrula
        4) Tab'ı kapat, ana tab'a dön
        """
        log.info("STEP 18 | Collect postings on list")
        cards = self.driver.find_elements(*self.POSTING_CARDS)
        assert cards, "No postings found"

        main_handle = self.driver.current_window_handle
        actions = ActionChains(self.driver)

        to_check = cards[:max_tabs]
        log.info(f"STEP 19 | For each posting, open Apply in new tab and verify application form (count={len(to_check)})")

        for idx, card in enumerate(to_check, start=1):
            title = card.find_element(*self.POSTING_NAME).text.strip()
            apply_link = card.find_element(*self.POSTING_APPLY_LIST)

            log.info(f"STEP 19.{idx} | CTRL+Click list Apply -> new tab | {title}")
            actions.key_down(Keys.CONTROL).click(apply_link).key_up(Keys.CONTROL).perform()

            # Yeni tab açılmasını bekle
            self.wait.until(lambda d: len(d.window_handles) > 1)
            new_handle = [h for h in self.driver.window_handles if h != main_handle][-1]
            self.driver.switch_to.window(new_handle)

            # Posting detail sayfası geldi mi
            self.wait.until(lambda d: "jobs.lever.co/insiderone" in d.current_url)
            log.info(f"...posting detail opened: {self.driver.current_url}")

            # "Apply for this job" butonuna tıkla (bu /apply'a götürür)
            log.info(f"STEP 19.{idx}.a | Click 'Apply for this job'")
            self.wait.until(EC.element_to_be_clickable(self.APPLY_FOR_THIS_JOB)).click()

            # /apply sayfası doğrula
            log.info(f"STEP 19.{idx}.b | Verify application form page")
            self.wait.until(lambda d: "/apply" in d.current_url)
            self.wait.until(EC.presence_of_element_located(self.APPLICATION_FORM_CONTAINER))
            self.wait.until(EC.visibility_of_element_located(self.SUBMIT_YOUR_APPLICATION_H4))

            log.info(f"...application form verified: {self.driver.current_url}")

            # Tab'ı kapat, ana tab'a dön
            self.driver.close()
            self.driver.switch_to.window(main_handle)

            # Liste sayfası hala hazır mı
            self.wait.until(EC.visibility_of_element_located(self.POSTINGS_WRAPPER))

        log.info("STEP 20 | All application forms verified successfully")
        return self