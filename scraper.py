
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
import time

def scrape_ai_courses(topic):  # add topic as parameter
    # Chrome options
    chrome_options = Options()
    chrome_options.add_argument("--headless")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")

    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=chrome_options)

    # Use the topic in the URL
    query = topic.replace(" ", "%20")
    url = f"https://www.coursera.org/search?query={query}"

    driver.get(url)
    time.sleep(5)  # wait for page to load

    courses = []
    titles = driver.find_elements(By.TAG_NAME, "h3")
    for t in titles:
        courses.append(t.text)

    driver.quit()
    return courses