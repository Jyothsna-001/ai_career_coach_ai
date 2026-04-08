import ollama

# Take input FIRST
skills = input("Enter your skills: ")
interests = input("Enter your interests: ")
goal = input("Enter your goal: ")

# THEN create prompt
prompt = f"""
You are an AI career coach.

User details:
Skills: {skills}
Interests: {interests}
Goal: {goal}

Suggest exactly 3 career options.

Format your response like this:

1. Career Name
   - Why it fits
   - Key skills needed
"""

# Call model
response = ollama.chat(
    model='mistral',
    messages=[{"role": "user", "content": prompt}]
)

# Print output
print("\nAI Suggestions:\n")
print(response['message']['content'])