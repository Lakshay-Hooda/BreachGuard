from dotenv import load_dotenv
import os
load_dotenv() # This loads the variables from your .env file
from flask import Flask, request, jsonify, render_template
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
import hashlib
import requests
import google.generativeai as genai
import math
import os

app = Flask(__name__)

# --- 1. SECURITY FEATURE: RATE LIMITING (DDoS Protection) ---
limiter = Limiter(
    get_remote_address,
    app=app,
    default_limits=["200 per day", "50 per hour"]
)

# Configure your Google AI Studio API key here
api_key = os.getenv("GEMINI_API_KEY")
genai.configure(api_key=api_key)
model = genai.GenerativeModel('gemini-pro')

def get_remediation_advice(breach_context):
    prompt = f"Act as a cybersecurity expert. A user's data was exposed in the following context: {breach_context}. Give a 3-step, highly actionable bulleted list on how to secure themselves immediately. Keep it brief."
    try:
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return "1. Change your password immediately.\n2. Enable Two-Factor Authentication (2FA).\n3. Monitor your accounts for suspicious activity."

# --- 2. SECURITY FEATURE: LOCAL ENTROPY CALCULATOR ---
def calculate_entropy(password):
    pool_size = 0
    if any(c.islower() for c in password): pool_size += 26
    if any(c.isupper() for c in password): pool_size += 26
    if any(c.isdigit() for c in password): pool_size += 10
    if any(not c.isalnum() for c in password): pool_size += 32
    
    if pool_size == 0: return 0
    
    entropy = len(password) * math.log2(pool_size)
    return round(entropy, 2)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/check_password', methods=['POST'])
@limiter.limit("5 per minute") # Protects this specific endpoint
def check_password():
    data = request.json
    password = data.get('password')
    
    if not password:
        return jsonify({"error": "Password is required"}), 400

    # Calculate mathematical strength locally
    entropy = calculate_entropy(password)
    
    # Hashing and k-Anonymity
    sha1_password = hashlib.sha1(password.encode('utf-8')).hexdigest().upper()
    prefix, suffix = sha1_password[:5], sha1_password[5:]
    
    url = f"https://api.pwnedpasswords.com/range/{prefix}"
    response = requests.get(url)
    
    if response.status_code == 200:
        hashes = (line.split(':') for line in response.text.splitlines())
        for h, count in hashes:
            if h == suffix:
                advice = get_remediation_advice("A general password breach database")
                return jsonify({"breached": True, "count": int(count), "entropy": entropy, "advice": advice})
                
    return jsonify({"breached": False, "count": 0, "entropy": entropy, "advice": "Your password is not in known breach databases."})

# --- 3. SECURITY FEATURE: EMAIL BREACH LOOKUP ---
@app.route('/check_email', methods=['POST'])
@limiter.limit("5 per minute")
def check_email():
    data = request.json
    email = data.get('email')
    
    if not email:
        return jsonify({"error": "Email is required"}), 400

    # In a real production app, you would call the HIBP Email API here.
    # Since it requires a paid tier, we simulate a mock response for your portfolio.
    mock_breaches = ["LinkedIn (2012) - Passwords, Email Addresses", "Canva (2019) - Geographic locations, Names, Passwords"]
    
    if "test" in email.lower(): # Simple mock logic: if email has 'test', show breach
        context = f"The email was found in these breaches: {', '.join(mock_breaches)}"
        advice = get_remediation_advice(context)
        return jsonify({"breached": True, "breaches": mock_breaches, "advice": advice})
        
    return jsonify({"breached": False, "advice": "No historical breaches found for this email."})

if __name__ == '__main__':
    app.run(debug=True)