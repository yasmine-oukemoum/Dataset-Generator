
from scraper import scrape_ai_courses
from ai_agent import generate_dataset

# Step 1: scrape courses
data = scrape_ai_courses()

# Step 2: generate dataset using LLM
dataset = generate_dataset(data)

# Step 3: print & save
print(dataset)

with open("dataset.txt", "w", encoding="utf-8") as f:
    f.write(dataset)