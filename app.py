"""
Flask backend for the Real-Time AI Crop Advisory Chatbot.
Handles user inputs, generates prompts, and interacts with OpenRouter API.
"""

from flask import Flask, request, jsonify, render_template
import requests
from prompts import generate_prompt

app = Flask(__name__)

# OpenRouter API configuration
OPENROUTER_API_URL = "https://openrouter.ai/api/v1/chat/completions"
# Note: Replace 'YOUR_OPENROUTER_API_KEY' with your actual API key from OpenRouter
OPENROUTER_API_KEY = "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"  # Get from https://openrouter.ai/keys
MODEL = "meta-llama/llama-3.2-3b-instruct:free"  # Free tier model

@app.route('/')
def index():
    """Serve the main landing page."""
    return render_template('index.html')

@app.route('/chatbot')
def chatbot():
    """Serve the chatbot page."""
    return render_template('chatbot.html')

@app.route('/chat', methods=['POST'])
def chat():
    """
    Handle chat requests: receive user inputs, generate prompt,
    query LLM via OpenRouter, and return response.
    """
    try:
        data = request.get_json()
        crop_name = data.get('crop_name', '').strip()
        growth_stage = data.get('growth_stage', '').strip()
        observed_issue = data.get('observed_issue', '').strip()

        if not crop_name or not growth_stage or not observed_issue:
            return jsonify({'error': 'All fields (crop_name, growth_stage, observed_issue) are required.'}), 400

        # Generate prompt
        prompt = generate_prompt(crop_name, growth_stage, observed_issue)

        # Prepare API request
        headers = {
            'Authorization': f'Bearer {OPENROUTER_API_KEY}',
            'Content-Type': 'application/json'
        }
        payload = {
            'model': MODEL,
            'messages': [{'role': 'user', 'content': prompt}],
            'max_tokens': 500,  # Limit response length
            'temperature': 0.7
        }

        # Make API call
        response = requests.post(OPENROUTER_API_URL, headers=headers, json=payload)
        response.raise_for_status()  # Raise error for bad status codes

        # Parse response
        try:
            api_response = response.json()
            ai_message = api_response['choices'][0]['message']['content'].strip()
        except ValueError as e:
            return jsonify({'error': f'Invalid JSON response from API: {str(e)}. Response text: {response.text[:200]}'}), 500

        return jsonify({'response': ai_message})

    except requests.exceptions.RequestException as e:
        return jsonify({'error': f'API request failed: {str(e)}'}), 500
    except Exception as e:
        return jsonify({'error': f'An error occurred: {str(e)}'}), 500

if __name__ == '__main__':
    app.run(debug=True)
