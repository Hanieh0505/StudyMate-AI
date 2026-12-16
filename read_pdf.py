from pypdf import PdfReader

reader = PdfReader("lesson.pdf")

full_text = ""
for page in reader.pages:
    full_text += page.extract_text() + "\n"


print("Pages:", len(reader.pages))

print("total characters:", len(full_text))
print(full_text[:500])