from google import genai

client = genai.Client(api_key="AIzaSyA8kXBv4IsVOw_n5ryc1MPU5J0oH12l_VQ")

response = client.models.generate_content(
    model="gemini-1.5-flash",
    contents="Say hello in one sentence"
)

print(response.text)
