from google import genai

client = genai.Client(api_key="AIzaSyDehjUaqFaYxmKx3TZVJCtv4AAQgTECMag")

response = client.models.generate_content(
    model="gemini-2.0-flash",
    contents="Hello, teach me English!"
)

print(response.text)