from flask import Flask, render_template, request, jsonify
import math, re, random, string

app = Flask(__name__)

COMMON_PATTERNS = ["1234", "abcd", "qwerty", "asdf", "password"]
PERSONAL_WORDS = ["ganesh", "reddy", "admin", "user"]

def entropy(password):
    charset = 0
    if re.search(r'[a-z]', password): charset += 26
    if re.search(r'[A-Z]', password): charset += 26
    if re.search(r'[0-9]', password): charset += 10
    if re.search(r'[^a-zA-Z0-9]', password): charset += 32
    if charset == 0: return 0
    return len(password) * math.log2(charset)

def crack_time(ent):
    guesses = 1e9
    seconds = (2 ** ent) / guesses
    if seconds < 60: return f"{seconds:.2f} seconds"
    if seconds < 3600: return f"{seconds/60:.2f} minutes"
    if seconds < 86400: return f"{seconds/3600:.2f} hours"
    if seconds < 31536000: return f"{seconds/86400:.2f} days"
    return f"{seconds/31536000:.2f} years"

def has_pattern(password):
    lower = password.lower()
    if re.search(r'(.)\1\1', password): return True
    if any(p in lower for p in COMMON_PATTERNS): return True
    if re.search(r'012|123|234|345|456|567|678|789', password): return True
    return False

def has_personal_info(password):
    lower = password.lower()
    if any(word in lower for word in PERSONAL_WORDS): return True
    if re.search(r'19\d{2}|20\d{2}', password): return True
    return False

def suggest_password():
    chars = string.ascii_letters + string.digits + "!@#$%^&*"
    return ''.join(random.choice(chars) for _ in range(12))

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/check', methods=['POST'])
def check():
    password = request.json['password']

    ent = entropy(password)
    strength = min(100, int((ent / 60) * 100))

    warnings = []
    if has_pattern(password):
        warnings.append("Predictable pattern detected")
        strength -= 20

    if has_personal_info(password):
        warnings.append("Personal information detected")
        strength -= 20

    strength = max(0, strength)

    return jsonify({
        "strength": strength,
        "crack_time": crack_time(ent),
        "suggestion": suggest_password(),
        "warnings": warnings
    })

if __name__ == "__main__":
    app.run(debug=True)