# app.py
from flask import Flask, request, jsonify, send_from_directory
import requests

app = Flask(__name__)

# Your new, correct API Key and the matching URL
API_KEY = "596ab741d3204380999f25e36da639a9"
API_URL = "https://emailreputation.abstractapi.com/v1/"

# This is the backend logic that calls the API
@app.route('/verify-email', methods=['POST'])
def verify_email():
    data = request.get_json()
    email_to_check = data.get('email')

    if not email_to_check:
        return jsonify({'error': 'Email is required'}), 400

    try:
        response = requests.get(
            API_URL,
            params={'api_key': API_KEY, 'email': email_to_check}
        )
        return jsonify(response.json())
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# This route will serve your HTML file to the browser
@app.route('/')
def index():
    return send_from_directory('.', 'index.html')

if __name__ == '__main__':
    app.run(debug=True)