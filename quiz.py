from pypdf import PdfReader
from google import genai
from dotenv import load_dotenv
import json


load_dotenv()
reader = PdfReader('lesson.pdf')

full_text = ""
for page in reader.pages:
    full_text += page.extract_text() + "\n"


client = genai.Client()



def user():
           
        response = client.models.generate_content(
                model = "gemini-3.5-flash-lite",
                contents = f"""Create 5 multiple choice questions from the lesson text below.
                return ONLY a JSON list, no extra text, in exactly this format:
                [{{"question":  "...", "options": ["...", "...", "...", "..."], "answer": "..."}}]

                Lesson:
                {full_text}"""
                )

        questions = json.loads(response.text)

        for q in questions:
            print(q["question"])
            for number, option in enumerate(q["options"], start=1):
                    print(number, option)
            user_number = int(input("Enter your answer number: "))
            chosen = q["options"][user_number - 1]
            if chosen == q["answer"]:
                print("Correct!")
            else:
                print(f"Incorrect. The correct answer is: {q['answer']}")


def main():
    user()

if __name__ == '__main__':
    main()