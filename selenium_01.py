from selenium import webdriver
import os

from selenium.webdriver.common.by import By

os.environ['PATH']  += r'C:\Users\Asus\chromedriver'

driver = webdriver.Chrome()
driver.get("https://www.saucedemo.com/")

driver.implicitly_wait(3)
my_element = driver.find_element("id", "login-button")
my_element.click()

progress_element = driver.find_element(By.className("login_credentials_wrap"))
print(progress_element)