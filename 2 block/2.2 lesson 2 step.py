from selenium import webdriver
from selenium.webdriver.common.by import By
import time
from selenium.webdriver.support.ui import Select

link = "https://suninjuly.github.io/selects2.html"
#link = "https://suninjuly.github.io/selects1.html"


try:
    browser = webdriver.Chrome()
    browser.get(link)

    input1 = browser.find_element(By.XPATH, "//span[@id='num1']").text
    input2 = browser.find_element(By.XPATH, "//span[@id='num2']").text
    x = (int(input1) + int(input2))
    print(x)
    select = Select(browser.find_element(By.TAG_NAME, "select"))
    select.select_by_value((str(x)))
    input3 = browser.find_element(By.XPATH, "//button[text()='Submit']")
    if input3.is_displayed():
        input3.click()
    else:
        time.sleep(2)
        input3.click()


finally:
    # успеваем скопировать код за 30 секунд
    time.sleep(5)
    # закрываем браузер после всех манипуляций
    browser.quit()

# не забываем оставить пустую строку в конце файла