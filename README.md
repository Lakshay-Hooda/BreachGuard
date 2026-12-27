# 🛡️ BreachGuard – API-Driven Threat Analyzer

BreachGuard is a secure, privacy-preserving credential auditing and incident response tool built with Python (Flask) and a modern dark-themed web interface. The application allows users to check if their passwords have been exposed in historical data breaches without ever transmitting the full password over the network, calculates mathematical password strength locally, scans email addresses for exposure, and leverages generative AI to construct actionable remediation strategies.

---

## 🚀 Key Features

* **Privacy-Preserving Password Checking (k-Anonymity):** Implements the k-Anonymity protocol using SHA-1 hashing. Only the first 5 characters of the password hash are sent over the network to the *Have I Been Pwned (HIBP)* API. Suffix matching is performed locally, ensuring absolute data privacy.
* **Local Password Entropy Calculator:** Mathematically evaluates password strength using the formula E = L × log₂(R) before any API interaction occurs, providing immediate feedback on password complexity.
* **AI-Powered Remediation Advice:** Integrates the Google Gemini Pro API via Google AI Studio. If a breach is detected, the backend feeds context into the model to deliver a highly structured, 3-step actionable security response plan.
* **Built-in DDoS & API Abuse Protection:** Enforces application-layer security via `Flask-Limiter`. Sensitive authentication routes are restricted to a maximum of 5 requests per minute per IP address.
* **Email Exposure Hub:** Allows users to audit email exposure across historical data leaks and automatically generates targeted defensive advice based on the leaked data parameters.

---

## 🛠️ Tech Stack

* **Backend Framework:** Python 3.13, Flask
* **Security & Crypto:** `hashlib` (SHA-1), `math` (Entropy analysis), `Flask-Limiter` (Rate limiting)
* **AI Integration:** `google-generativeai` (Gemini Pro)
* **Frontend Interface:** Pure HTML5, CSS3 (Modern Dark Theme), Vanilla JavaScript (Asynchronous Fetch API)

---

## 📐 How it Works (The k-Anonymity Protocol)

1. The frontend securely sends the plain-text password to the Flask backend over an encrypted route.
2. The backend generates a SHA-1 hash of the password (e.g., `CBFDAAC86E07E9...`).
3. The hash is split: The prefix (`CBFDA`) is sent to the HIBP API, while the suffix (`AC86E07E9...`) remains strictly local.
4. The API returns a list of all known compromised suffixes starting with that prefix.
5. The backend locally checks for a match. **The full hash or password is never exposed to the internet.**

---

## 💻 Installation & Local Setup

### Prerequisites
* Python 3.13 installed globally on your machine.
* A Gemini API key from [Google AI Studio](https://aistudio.google.com/).

### 1. Open Your Terminal
Open the VS Code terminal. Ensure you are inside the `BreachGuard` directory.

### 2. Install Required Dependencies
Because Windows may default to an older Python version, execute this exact command in your terminal to force the installation into your active Python 3.13 environment:

~~~powershell
& "C:\Users\%User%\AppData\Local\Programs\Python\Python313\python.exe" -m pip install Flask requests google-generativeai Flask-Limiter python-dotenv
~~~

### 3. Configure Environment Variables
Create a file named `.env` in the root folder of the project:

~~~text
GEMINI_API_KEY=your_actual_google_ai_studio_api_key_here
~~~

*(Note: The `.env` file is explicitly ignored in `.gitignore` to prevent secret leakage.)*

### 4. Run the Application

~~~powershell
& "C:\Users\%User%\AppData\Local\Programs\Python\Python313\python.exe" app.py
~~~

Open your browser and navigate to `http://127.0.0.1:5000` to interact with the platform.

---

## 🔒 Security & Environment Hardening
This repository strictly follows modern cybersecurity development guidelines:
* **Secrets Management:** Sensitive keys are handled using runtime environment injections (`python-dotenv`).
* **Rate Limits:** Defends local server resources from automated script attacks and brute-force lookup attempts.
* **Data Minimization:** No user inputs, passwords, or emails are tracked, logged, or retained in any local storage or session cache.

---

## 📄 License
This project is open-source and available under the [MIT License](LICENSE).
