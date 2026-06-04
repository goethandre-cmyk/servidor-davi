import google.generativeai as genai
genai.configure(api_key="AIzaSyD7R5ovAln49fvJVYyPLMUQ5eZnMBVGLAI")
model = genai.GenerativeModel('gemini-1.5-flash')
response = model.generate_content("Diga Oi")
print(response.text)