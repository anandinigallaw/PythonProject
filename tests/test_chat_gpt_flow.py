import pytest

from pages.chat_page import ChatPage
from pages.login_page import LoginPage
# from pages.chat_page import ChatPage


@pytest.mark.High
def test_chat_gpt_flow(driver):
    login_page = LoginPage(driver)
    chat_page = ChatPage(driver)
    login_page.load()
    login_page.login()

    message = 'what is the capital of france'
    chat_page.send_message(message)
    response = chat_page.get_response()
    assert 'Paris' in response
