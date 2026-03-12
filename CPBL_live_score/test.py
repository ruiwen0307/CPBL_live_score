import requests
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import time
url = "https://www.cpbl.com.tw/"
headers = {"User-Agent": "Mozilla/5.0"}
REFLASH_INTERVAL = 600

driver = webdriver.Chrome()
driver.get(url)
driver.minimize_window()
time.sleep(5)
try:
    while True:
        driver.refresh()
        time.sleep(5)
        VSBox = driver.find_elements(By.CLASS_NAME, "VSBox")
        for game in VSBox:
            team_away = game.find_element(By.CLASS_NAME, "team_name").text
            team_away_score = game.find_element(By.CLASS_NAME, "num.away").text
            team_home = game.find_element(By.CLASS_NAME, "team_name").text
            team_home_score = game.find_element(By.CLASS_NAME, "num.home").text
            print(f"{team_away} {team_away_score} : {team_home_score} {team_home}")
        print(f"Waiting for {REFLASH_INTERVAL} seconds before refreshing...")
        time.sleep(REFLASH_INTERVAL)
except:
    print(f"An error occurred.")
finally:
    driver.quit()
