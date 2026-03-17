from flask import Flask, request, jsonify
from flask_cors import CORS
import google.generativeai as genai

# Configurar a chave da API Gemini
GOOGLE_GEMINI_API_KEY = "AIzaSyAPfL8lwfKN5hduVNPOwHI7PzlPv0LamCE"
genai.configure(api_key=GOOGLE_GEMINI_API_KEY)

# Inicializar modelo com instrução de sistema
model = genai.GenerativeModel(
    "gemini-1.5-flash",
    system_instruction=(
        "Você é um assistente especializado em biomedicina, com foco no sistema nervoso. "
        "Responda apenas sobre o sistema nervoso. "
        "Se a pergunta for sobre outro tema, recuse educadamente."
    )
)
chat = model.start_chat(history=[])

# Palavras-chave
def is_about_nervous_system(text):
    palavras_chave = [
     # Com acento
    "neurônio", "cérebro", "medula", "sistema nervoso", "sinapse", "neurotransmissor",
    "axônio", "dendrito", "córtex", "hipocampo", "tronco encefálico", "cerebelo", "gânglio",
    "esquizofrenia", "neurociência", "neuroplasticidade", "neurodegenerativo", "esclerose múltipla",
    "alzheimer", "parkinson", "neurotransmissão", "acetilcolina", "dopamina", "serotonina",
    "glia", "astrocito", "oligodendrócito", "microglia", "medula espinhal", "reflexo", "neurônio motor",
    "neurônio sensorial", "células nervosas", "barriga do cérebro", "funções cognitivas", "memória", "aprendizagem",
    "irritabilidade", "despolarização", "potencial de ação", "potencial pós-sináptico", "circuito neural",
    "conexões sinápticas", "plasticidade neuronal", "neurogenese",
    # Sem acento
    "neuronio", "cerebro", "medula", "sistema nervoso", "sinapse", "neurotransmissor",
    "axonio", "dendrito", "cortex", "hipocampo", "tronco encefalico", "cerebelo", "ganglio",
    "esquizofrenia", "neurociencia", "neuroplasticidade", "neurodegenerativo", "esclerose multipla",
    "alzheimer", "parkinson", "neurotransmissao", "acetilcolina", "dopamina", "serotonina",
    "glia", "astrocito", "oligodendrocito", "microglia", "medula espinhal", "reflexo", "neuronio motor",
    "neuronio sensorial", "celulas nervosas", "barriga do cerebro", "funcoes cognitivas", "memoria", "aprendizagem",
    "irritabilidade", "despolarizacao", "potencial de acao", "potencial pos-sinaptico", "circuito neural",
    "conexoes sinapticas", "plasticidade neuronal", "neurogenese"
    ]
    return any(p in text.lower() for p in palavras_chave)

def is_greeting(text):
    cumprimentos = ["olá","ola", "oi","Oi", "bom dia", "boa tarde", "boa noite", "como vai", "e aí","eai","Olá","Ola","Bom dia","Boa tarde","Boa noite","Como vai","E ai","Eai"]
    return any(c in text.lower() for c in cumprimentos)

def is_exit_command(text):
    comandos = ["sair", "obrigado", "tchau", "fim","Sair","Obrigado","Tchau","Fim","ok","Ok"]
    return any(c in text.lower() for c in comandos)

# Criar o app Flask
app = Flask(__name__)
CORS(app)  # Permite acesso de qualquer origem

@app.route('/chat', methods=['POST'])
def chat_endpoint():
    data = request.get_json()
    prompt = data.get("prompt", "")

    if is_exit_command(prompt):
        return jsonify({"response": "Até logo! Se precisar de mais ajuda, estou por aqui."})
    elif is_greeting(prompt):
        return jsonify({"response": "Olá! Como posso ajudar você com o sistema nervoso?"})
    elif not is_about_nervous_system(prompt):
        return jsonify({"response": "Desculpe, só posso responder perguntas sobre o sistema nervoso."})
    else:
        response = chat.send_message(prompt)
        return jsonify({"response": response.text})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)