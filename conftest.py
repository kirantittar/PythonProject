import pytest
import os
import time
from selenium import webdriver

# ✅ DRIVER FIXTURE (THIS WILL BE SHARED)
@pytest.fixture()
def driver():
    driver = webdriver.Edge()
    driver.maximize_window()
    driver.implicitly_wait(10)
    yield driver
    driver.quit()


# ✅ SCREENSHOT HOOK
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item):

    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:

        driver = item.funcargs.get("driver", None)

        if driver:
            folder = "Screenshots"
            if not os.path.exists(folder):
                os.makedirs(folder)

            timestamp = time.strftime("%Y%m%d-%H%M%S")
            file_name = f"{item.name}_{timestamp}.png"

            driver.save_screenshot(os.path.join(folder, file_name))