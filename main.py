from fastapi import FastAPI
from pydantic import BaseModel
import google.generativeai as genai

# Use o modelo gemini-pro que é mais estável para testes de integração
genai.configure(api_key="AIzaSyD7R5ovAln49fvJVYyPLMUQ5eZnMBVGLAI")
model = genai.GenerativeModel('models/gemini-3.5-flash')

app = FastAPI()
@app.get("/modelos")
def listar_modelos():
    lista = []
    for m in genai.list_models():
        if 'generateContent' in m.supported_generation_methods:
            lista.append(m.name)
    return {"modelos_disponiveis": lista}

class Medicao(BaseModel):
    valor_glicose: int
    momento: str

@app.post("/registrar")
def receber_medicao(medicao: Medicao):
    try:
        prompt = f"O paciente Davi registrou {medicao.valor_glicose} mg/dL no momento: {medicao.momento}. Dê uma resposta curta e orientadora para ele."
        response = model.generate_content(prompt)
        return {
            "status": "sucesso",
            "IA_resposta": response.text
        }
    except Exception as e:
        return {"status": "erro", "detalhe": str(e)}