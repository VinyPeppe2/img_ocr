# app.py
from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv
import os
import requests
import io

# Carrega variáveis do arquivo .env
load_dotenv()

app = Flask(__name__)
# Permitir CORS para que o frontend React (localhost:3000 ou similar) possa se comunicar
CORS(app) 

# Pega a chave API do ambiente (segura)
OCR_API_KEY = os.getenv("OCR_SPACE_API_KEY")

@app.route('/api/ocr-proxy', methods=['POST'])
def ocr_proxy():
    # 1. Checar a chave API
    if not OCR_API_KEY:
        return jsonify({"error": "Chave API não configurada no servidor."}), 500

    # 2. Verificar se o arquivo foi enviado
    if 'file' not in request.files:
        return jsonify({"error": "Nenhum arquivo 'file' encontrado na requisição."}), 400

    file = request.files['file']
    
    # Preparar a requisição para o OCR.space
    # O arquivo é enviado como bytes, e os parâmetros são enviados como dados POST
    ocr_payload = {
        'apikey': OCR_API_KEY,
        'language': 'por',
        'isOverlayRequired': 'false',
        'OCREngine': '2'
    }

    # O requests precisa do arquivo em um formato de dicionário de arquivos
    ocr_files = {
        'file': (file.filename, file.stream, file.mimetype)
    }

    try:
        # 3. Enviar a requisição para o OCR.space
        response = requests.post(
            'https://api.ocr.space/parse/image',
            data=ocr_payload,
            files=ocr_files
        )
        response.raise_for_status() # Levanta exceção para códigos de erro HTTP
        
        # 4. Retornar a resposta do OCR.space diretamente para o frontend
        return jsonify(response.json())

    except requests.exceptions.RequestException as e:
        app.logger.error(f"Erro ao chamar OCR.space: {e}")
        return jsonify({"error": f"Erro de comunicação com o serviço OCR: {e}"}), 502

@app.route('/', methods=['GET'])
def status():
    return "Servidor Proxy OCR Flask rodando! Chave API segura no backend.", 200

if __name__ == '__main__':
    # Roda o servidor na porta 5000 (padrão do seu código TSX)
    # host='0.0.0.0' permite acesso de outras máquinas na rede local
    app.run(host='0.0.0.0', port=5000, debug=True)