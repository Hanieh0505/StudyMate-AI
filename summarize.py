from pypdf import PdfReader

from dotenv import load_dotenv
from google import genai
from google.genai import types


load_dotenv()
reader = PdfReader("lesson.pdf")

full_text = ""
for page in reader.pages:
    full_text += page.extract_text() + "\n"



client = genai.Client()

config = types.GenerateContentConfig(
    system_instruction="You are a polite study assistant. Answer using ONLY the lesson text given. If the answer is not in the lesson, say: This is not covered in the lesson. Keep answers short and clear, in the same language as the question."
)

def user():
    user_input = input("enter your question: (for terminate press q)").lower().strip()
    history = []
    history.append(types.Content(role='user', parts=[
        types.Part(text=f"Lesson:\n{full_text}")
    ]))
    while user_input != 'q':
        history.append(types.Content(role="user", parts=[
            types.Part(text=user_input)
        ]))


        response = client.models.generate_content(
                model = "gemini-3.5-flash-lite",
                contents = history,
                config=config
                )

        print(response.text)
        user_input = input("enter your question: (for terminate press q)").lower().strip()
        history.append(types.Content(role='model', parts=[types.Part(text=response.text)]))

def  main():
    user()
if __name__ == '__main__':
    main()