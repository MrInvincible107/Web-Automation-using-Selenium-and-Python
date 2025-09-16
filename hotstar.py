from selenium import webdriver
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

driver = webdriver.Chrome("C:\Users\Saksham Budhiraja\PycharmProjects\pythonProject\chromedriver.exe")
driver.get("https://www.hotstar.com")

def searchbar():

    driver.implicitly_wait(100)
    time.sleep(5)
    search=driver.find_element(By.XPATH, '//*[@id="searchField"]')
    search.send_keys("avengers")
    search.send_keys((Keys.RETURN))
    driver.implicitly_wait(100)
    time.sleep(5)
def login():
    log=driver.find_element(By.XPATH, '//*[@id="app"]/div/div/div[1]/div[1]/div/div[2]/div/div[5]/div')
    log.click()
    driver.implicitly_wait(100)
    ax=driver.find_element(By.XPATH, '//*[@id="phoneNo"]')
    driver.implicitly_wait(100)
    ax.send_keys("9990009400")
    driver.find_element(By.XPATH, '//*[@id="app"]/div/div/div[1]/div[3]/div/div/div[1]/div/div[2]/div/div[1]/div/div/div[3]/button').click()
    time.sleep(5)
def home():
    driver.find_element(By.XPATH, '//*[@id="app"]/div/div/div[1]/div[1]/div/div[2]/div/div[2]/a/img').click()
    time.sleep(5)
def freddyplay():
    time.sleep(5)
    driver.find_element(By.XPATH, '//*[@id="app"]/div/div/div[1]/div[2]/div[2]/div/div/div/div[3]/div/div/div/div[2]/div/div/div/div[3]/div/div/div/article/a/div[2]/div[1]').click()
    time.sleep(5)
    driver.find_element(By.XPATH,'//*[@id="app"]/div/div/div[1]/div[2]/div[1]/div/div[3]/div[2]/div/div[1]/div[1]/a/div/div[1]/div').click()
    time.sleep(5)
searchbar()
home()
freddyplay()
login()