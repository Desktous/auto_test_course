import pytest
from selenium import webdriver
import json
from pathlib import Path
from selenium.webdriver.chrome.options import Options


def pytest_addoption(parser):
    parser.addoption('--language', action='store', default='en',
                     help="Choose language: ru, en, fr, etc...")


@pytest.fixture(scope="function")
def browser(request):
    browser_lan = request.config.getoption("language")
    options = Options()
    # Передаем выбранный язык в настройки Chrome
    options.add_experimental_option('prefs', {'intl.accept_languages': browser_lan})
    browser = webdriver.Chrome(options=options)
    yield browser
    print("\nquit browser..")
    browser.quit()


@pytest.fixture(scope="session")
def load_config():
    print("Открываем файл с конфигом в режиме чтения")
    config_path = Path(__file__).parent / "config.json"
    with open(config_path, 'r') as config_file:
        print("С помощью библиотеки json читаем и возвращаем результат")
        config = json.load(config_file)
        return config

