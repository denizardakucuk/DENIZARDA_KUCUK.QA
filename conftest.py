import os
import pytest
from datetime import datetime

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        driver = item.funcargs.get("driver")
        if driver:
            os.makedirs("screenshots", exist_ok=True)
            ts = datetime.now().strftime("%Y%m%d_%H%M%S")
            name = f"{item.name}_{ts}.png".replace("/", "_").replace("\\", "_")
            path = os.path.join("screenshots", name)
            try:
                driver.save_screenshot(path)
                print(f"\n[SCREENSHOT SAVED] {path}")
            except Exception as e:
                print(f"\n[SCREENSHOT ERROR] {e}")