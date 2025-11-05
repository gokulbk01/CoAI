from keys import gemini_key
from google import genai
from google.genai import types
import pathlib

client = genai.Client(api_key=gemini_key)
# Retrieve and encode the PDF byte
filepath = pathlib.Path('Gokul_Resume.pdf')

prompt = "Summarize this document"
response = client.models.generate_content(
  model="gemini-2.5-flash",
  contents=[
      types.Part.from_bytes(
        data=filepath.read_bytes(),
        mime_type='application/pdf',
      ),
      prompt])
print(response.text)