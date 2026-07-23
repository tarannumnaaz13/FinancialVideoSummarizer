from openai import OpenAI

client = OpenAI(
    api_key=getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
)

response = client.chat.completions.create(
    model="google/gemini-2.5-flash",
    messages=[
        {
            "role": "user",
            "content": "Summarize this text in 5 bullet points."
        }
    ],
    max_tokens=200,   # Limit output
)

print(response.choices[0].message.content)
