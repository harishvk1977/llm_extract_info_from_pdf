from pypdf import PdfReader

def extract_pdf_text(path):
    reader = PdfReader(path)
    text = ""
    for page in reader.pages:
        text += page.extract_text() + "\n"
    return text

pdf_text = extract_pdf_text("myfile.pdf")

from openai import OpenAI
client = OpenAI(base_url="http://localhost:8000/v1", api_key="notneeded")

response = client.chat.completions.create(
    model="your-llm-model",
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": f"Here is the PDF text:\n\n{pdf_text}\n\nExtract the information I need: ..."}
    ]
)

print(response.choices[0].message["content"])
