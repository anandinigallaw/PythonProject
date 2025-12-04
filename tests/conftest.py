import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium_stealth import stealth

@pytest.fixture(scope="session")
def driver():
    options = webdriver.ChromeOptions()
    service = Service(ChromeDriverManager().install())

    driver = webdriver.Chrome(service=service, options=options)
    stealth(driver,
            vendor="Google Inc.",
            platform="Win32",
            webgl_vendor="Intel Inc.",
            renderer="Intel Iris OpenGL Engine",
            fix_hairline=True)
    driver.implicitly_wait(10)
    driver.maximize_window()
    yield driver
    driver.quit()
