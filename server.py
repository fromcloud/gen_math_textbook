from flask import Flask, request, jsonify
from flask_cors import CORS
import requests

app = Flask(__name__)
CORS(app)

ANTHROPIC_API_URL = "https://api.anthropic.com/v1/messages"

@app.route('/api/messages', methods=['POST'])
def proxy():
    try:
        data = request.get_json()
        api_key = request.headers.get('x-api-key', '')
        
        headers = {
            'Content-Type': 'application/json',
            'x-api-key': api_key,
            'anthropic-version': '2023-06-01'
        }
        
        response = requests.post(
            ANTHROPIC_API_URL,
            json=data,
            headers=headers
        )
        
        return jsonify(response.json()), response.status_code
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    print("✅ 수능패턴 서버 시작!")
    print("📌 브라우저에서 http://localhost:5000 으로 접속하세요")
    app.run(debug=True, port=5000)
