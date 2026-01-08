from openai import OpenAI

# Read API key from file
with open("api_key.txt", "r") as f:
    api_key = f.read().strip()

client = OpenAI(api_key=api_key)

response = client.chat.completions.create(
    model="gpt-3.5-turbo",
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Explain how photosynthesis works in simple terms."}
    ]
)

print(response.choices[0].message.content)
