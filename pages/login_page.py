from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait


class LoginPage:
    locator_dict = {
        'login': (By.XPATH, '//button[@data-testid="login-button"]'),
        'continue': (By.XPATH, '//button/div[contains(text(), "Continue with Google")]'),
        'chat_prompt': (By.XPATH, '//*[@id="prompt-textarea"]/p')
    }

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    def load(self):
        self.driver.get('https://chatgpt.com')

    def login(self):
        login = self.wait.until(EC.presence_of_element_located(self.locator_dict['login']))
        login.click()
        self.driver.save_screenshot('login.png')
        continue_button = self.wait.until(EC.element_to_be_clickable(self.locator_dict['continue']))
        continue_button.click()
        self.driver.save_screenshot('on_continue.png')
        WebDriverWait(self.driver, 60).until(EC.presence_of_element_located((self.locator_dict['chat_prompt'])))
        self.driver.save_screenshot('After_login.png')

