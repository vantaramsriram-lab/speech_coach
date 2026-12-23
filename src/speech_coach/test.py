from google import genai
from dotenv import load_dotenv
load_dotenv()
client = genai.Client()
# response = client.models.generate_content(
#         model="gemini-4-hydrogen",
#         contents="capital of india",
#     )
# print(response.text)
def test():
    for model in client.models.list():
      print(model.name)
if __name__ == "__main__":
    test()