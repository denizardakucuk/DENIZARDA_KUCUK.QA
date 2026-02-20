import os
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service

from pages.home_page import HomePage
from pages.careers_page import CareersPage
from pages.open_roles_page import OpenRolesPage
from pages.jobs_page import JobsPage
from utils.logger import get_logger

log = get_logger()

BASE_URL = "https://insiderone.com/"


@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")

    # Chrome internal loglarını sustur
    options.add_argument("--log-level=3")
    options.add_experimental_option("excludeSwitches", ["enable-logging"])

    # chromedriver servis loglarını çöpe at
    service = Service()
    service.log_path = os.devnull

    drv = webdriver.Chrome(service=service, options=options)
    drv.set_page_load_timeout(30)
    drv.implicitly_wait(2) # -> daha stabil olması için 2snlik beklemeler
    yield drv
    drv.quit()


def test_hiring_flow_full(driver):
    # InsiderOne -> Careers -> Open roles -> Lever jobs
    HomePage(driver).open(BASE_URL) \
        .verify_home() \
        .accept_cookies_if_present() \
        .go_to_careers()

    CareersPage(driver).verify_careers().click_explore_open_roles()
    OpenRolesPage(driver).verify_software_dev_block().click_open_positions()

    log.info("STEP 9 | Assert we are on Lever jobs page")
    assert "jobs.lever.co/insiderone" in driver.current_url, "Did not navigate to Lever jobs page"

    # Lever filters + validations + Apply -> Application Form
    JobsPage(driver).wait_page_ready() \
        .select_location_istanbul() \
        .select_team_quality_assurance() \
        .verify_all_jobs_match() \
        .open_each_listing_apply_then_open_form_in_new_tab(max_tabs=10)