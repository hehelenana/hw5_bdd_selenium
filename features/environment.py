from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait


def before_scenario(context, scenario):
    context.driver = webdriver.Chrome()
    context.driver.maximize_window()
    context.wait = WebDriverWait(context.driver, 10)


def after_scenario(context, scenario):
    context.driver.quit()

