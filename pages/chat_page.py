import time

from selenium.webdriver import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

class ChatPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    locator_dict = {
        'chat_prompt': (By.XPATH, '//*[@id="prompt-textarea"]/p'),
        'response': (By.XPATH, '(//div[@data-message-author-role="assistant"])[last()]'),
    }

    def send_message(self, message):
        prompt = self.wait.until(EC.presence_of_element_located(self.locator_dict.get('chat_prompt')))
        prompt.send_keys(message)
        self.driver.save_screenshot('Enter_message.png')
        prompt.send_keys(Keys.ENTER)

    def get_response(self):
        response = self.wait.until(EC.presence_of_element_located(self.locator_dict.get('response')))
        self.driver.save_screenshot('capture_response.png')
        return response.text
