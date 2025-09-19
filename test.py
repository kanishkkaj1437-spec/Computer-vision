from selenium import webdriver
from selenium.webdriver.common.keys import Keys
import time
import os

#PATH = r"C:/Users/Asus/chromedriver"
os.environ['PATH'] += r'C:\Users\Asus\chromedriver'

driver = webdriver.Chrome()

driver.get('https://demo.applitools.com/')
time.sleep(5)
USERNAME = 'dummy@email.com'
PASSWORD = 'dummy'
email = driver.find_element_by_id('username')
email.send_keys(USERNAME)
password = driver.find_element_by_id('password')
password.send_keys(PASSWORD)

sign_in = driver.find_element_by_id('log-in')
sign_in.click()

time.sleep(10)
