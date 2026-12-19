from pypdf import PdfReader
from google import genai
from dotenv import load_dotenv
import json

load_dotenv()
reader = PdfReader('lesson.pdf')
client = genai.Client()

full_text = ''
for page in reader.pages:
    full_text += page.extract_text()+"\n"


def user():
    prompt = f"Make 5 flashcards from this lesson. Reply with ONLY a JSON list. Lesson: {full_text}"

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )
    
    cards = json.loads(response.text)
    for card in cards:
        print(card["question"])
        input("Press Enter to see the answer....")
        print(card["answer"])

def main():
    user()
if __name__ == '__main__':
    main()