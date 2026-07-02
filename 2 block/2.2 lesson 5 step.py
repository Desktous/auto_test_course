
from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import math


link = "https://SunInJuly.github.io/execute_script.html"


def calc(x):
  return str(math.log(abs(12*math.sin(int(x)))))

try:
    browser = webdriver.Chrome()
    browser.get(link)

    x_element = browser.find_element(By.CSS_SELECTOR, "#input_value")
    x = x_element.text
    y = calc(x)
    pole = browser.find_element(By.ID, "answer")
    browser.execute_script("return arguments[0].scrollIntoView(true);", pole)
    pole.send_keys(y)
    check_box = browser.find_element(By.ID, "robotCheckbox")
    check_box.click()
    radio_button = browser.find_element(By.ID, "robotsRule")
    radio_button.click()
    button = browser.find_element(By.XPATH, "//button[text()='Submit']")
    button.click()


finally:
    # успеваем скопировать код за 30 секунд
    time.sleep(5)
    # закрываем браузер после всех манипуляций
    browser.quit()

# не забываем оставить пустую строку в конце файла