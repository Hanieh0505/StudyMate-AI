from pypdf import PdfReader

from dotenv import load_dotenv
from google import genai

load_dotenv()
reader = PdfReader("lesson.pdf")

full_text = ""
for page in reader.pages:
    full_text += page.extract_text() + "\n"



client = genai.Client()



def user():
    user_input = input("enter your question: (for terminate press q)").lower().strip()
    
    while user_input != 'q':
        response = client.models.generate_content(
                model = "gemini-3.5-flash-lite",
                contents = f"""You are a polite study assistant. Answer the question using ONLY the lesson text below. If the answer is not in the lesson, say: "This is not covered in the lesson." Keep the answer short and clear, in the same language as the question.

                                            Lesson:
                                            {full_text}

                                            Question: {user_input}"""
                )

        print(response.text)
        user_input = input("enter your question: (for terminate press q)").lower().strip()
        

def  main():
    user()
if __name__ == '__main__':
    main()