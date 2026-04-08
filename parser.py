from fake_useragent import UserAgent
from selenium import webdriver
from selenium.webdriver import ChromeOptions
from time import sleep
import random
from bs4 import BeautifulSoup

url_with_data = 'https://boards.by/local/ajax/map.php'
# test_url = 'https://2ip.ru/'

def setup_selenium():
    options = ChromeOptions()
    user_agent = UserAgent()
    options.add_argument(f'user-agent={user_agent.random}')
    options.add_argument('--headless')
    options.add_experimental_option("detach", True)
    driver = webdriver.Chrome(options=options)
    return driver

def get_data_from_site(driver):
    driver.get(url_with_data)
    sleep(round(random.randrange(2, 4) + random.random(), 2))
    content = driver.page_source
    soup = BeautifulSoup(content, features='html.parser')
    return soup

