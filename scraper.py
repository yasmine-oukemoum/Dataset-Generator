
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
import time

def scrape_ai_courses():
    # Chrome options
    chrome_options = Options()
    chrome_options.add_argument("--headless")  # run in background
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")

    # Automatically get ChromeDriver
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=chrome_options)

    url = "https://www.coursera.org/search?query=artificial%20intelligence"
    driver.get(url)
    time.sleep(5)  # wait for page to load

    courses = []
    titles = driver.find_elements(By.TAG_NAME, "h3")  # Coursera course titles
    for t in titles:
        courses.append(t.text)

    driver.quit()
    return courses