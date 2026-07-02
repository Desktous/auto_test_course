import os
from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import math
from selenium.webdriver.remote.file_detector import LocalFileDetector

link = "http://suninjuly.github.io/file_input.html"


def calc(x):
  return str(math.log(abs(12*math.sin(int(x)))))

try:
    browser = webdriver.Chrome()
    browser.get(link)

    name = browser.find_element(By.CSS_SELECTOR, "input[placeholder='Enter first name']")
    name.send_keys("Ivan")
    last_name = browser.find_element(By.CSS_SELECTOR, "input[placeholder='Enter last name']")
    last_name.send_keys("Ivan")
    email2 =browser.find_element(By.CSS_SELECTOR, "input[placeholder='Enter email']")
    email2.send_keys("ivan@ivan.com")
    button_download = browser.find_element(By.CSS_SELECTOR, '[name="file"]')
    # time.sleep(0.2)
    current_dir = os.path.abspath(os.path.dirname(__file__))  # получаем путь к директории текущего исполняемого файла
    file_path = os.path.join(current_dir, 'file.txt')
    button_download._parent.file_path = LocalFileDetector
    button_download.send_keys(file_path)
    print(f'File added in {button_download}')
    submit = browser.find_element(By.CSS_SELECTOR, 'button[type="submit"]')
    submit.click()

finally:
    # успеваем скопировать код за 30 секунд
    time.sleep(5)
    # закрываем браузер после всех манипуляций
    browser.quit()

# не забываем оставить пустую строку в конце файла