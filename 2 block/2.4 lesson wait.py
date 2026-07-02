import math
from pydoc import text

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

browser = webdriver.Chrome()
browser.get("http://suninjuly.github.io/explicit_wait2.html")

def calc(x):
  return str(math.log(abs(12*math.sin(int(x)))))

try:
    price = WebDriverWait(browser,15).until(EC.text_to_be_present_in_element((By.CSS_SELECTOR, "#price"), "100"))
    print(f'Здесь должна быть цена - {price}')
    button = browser.find_element(By.CSS_SELECTOR, "#book")
    button.click()
    element = browser.find_element(By.CSS_SELECTOR, "#input_value").text
    print(element)
    x = calc(element)
    print(x)
    inpit_block = browser.find_element(By.CSS_SELECTOR, "input#answer").send_keys(x)
    submit = browser.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

finally:
    time.sleep(1000)
    # закрываем браузер после всех манипуляций
    browser.quit()

# не забываем оставить пустую строку в конце файла