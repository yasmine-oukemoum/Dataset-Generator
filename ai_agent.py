
import subprocess

def generate_dataset(data):
    prompt = f"""
    Create a dataset from this scraped data:

    {data}

    Format as a table with columns:
    Title | Category | Level | Description | Platform
    """
    result = subprocess.run(
        ["ollama", "run", "llama3", prompt],
        capture_output=True,
        text=True
    )
    return result.stdout