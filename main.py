
from scraper import scrape_ai_courses
from ai_agent import generate_dataset

# Ask the user for a topic
topic = input("What topic do you want to create a dataset for? ")

# Step 1: scrape courses (pass topic to scraper)
data = scrape_ai_courses(topic)

# Step 2: generate dataset using LLM
dataset = generate_dataset(data)

# Step 3: print & save
print(dataset)

with open("dataset.txt", "w", encoding="utf-8") as f:
    f.write(dataset)