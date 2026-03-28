from llm import ask_llm

def generate_dataset(topic):
    
    prompt = f"""
    Create a dataset about {topic}
    Include:
    - columns
    - sample data
    - table format
    """

    response = ask_llm(prompt)

    return response