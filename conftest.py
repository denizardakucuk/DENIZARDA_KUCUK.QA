import os
import re
import pytest
from datetime import datetime


def _safe_filename(name: str) -> str:
    # Windows/macOS/Linux uyumlu dosya adı
    name = re.sub(r"[^\w\-\.]+", "_", name)
    return name[:180]  # aşırı uzun isimleri kırp


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when in ("setup", "call") and report.failed:
        driver = item.funcargs.get("driver")
        if not driver:
            return

        os.makedirs("screenshots", exist_ok=True)
        ts = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = _safe_filename(f"{item.name}_{report.when}_{ts}.png")
        path = os.path.join("screenshots", filename)

        try:
            driver.save_screenshot(path)
            print(f"\n[SCREENSHOT SAVED] {path}")
        except Exception as e:
            print(f"\n[SCREENSHOT ERROR] {e}")