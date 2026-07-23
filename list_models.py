from google import genai

client = genai.Client(api_key="AIzaSyDcCckNdafvs5mIUpodr9kMurzCOcJKcnQ")

for model in client.models.list():
    print(model.name)