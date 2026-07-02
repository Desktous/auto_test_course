from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import math

link = "http://suninjuly.github.io/find_link_text"

try:
    browser = webdriver.Chrome()
    browser.get(link)

    links = browser.find_element(By.LINK_TEXT, "224592")
    links.click()
    input1 = browser.find_element(By.CSS_SELECTOR, "input[name='first_name']")
    input1.send_keys("Ivan")
    input2 = browser.find_element(By.CSS_SELECTOR, "input[name='last_name']")
    input2.send_keys("Petrov")
    input3 = browser.find_element(By.XPATH, "//input[@name='firstname']")
    input3.send_keys("Smolensk")
    input4 = browser.find_element(By.XPATH, "(//input[@name='firstname'])[2]")
    input4.send_keys("Russia")
    button = browser.find_element(By.XPATH, "//button[text()='Submit']")
    button.click()


finally:
    # успеваем скопировать код за 30 секунд
    time.sleep(5)
    # закрываем браузер после всех манипуляций
    browser.quit()

# не забываем оставить пустую строку в конце файла