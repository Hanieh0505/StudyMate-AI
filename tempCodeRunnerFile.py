from pypdf import PdfReader
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()
reader = PdfReader("lesson.pdf")

full_text = ""
for page in reader.pages:
    full_text += page



client = genai.Client()

response = client.models.generate_content(
    model = "gemini-3.5-flash-lite",
    content = "you should go and read the pdf Summarize this lesson clearly for a student:\n\n " + full_text

)

print(response.text)