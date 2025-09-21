git init,
git add .
git commit -m "Initial commit"
git remote add origin https://github.com/YOUR_USERNAME/REPO_NAME.git
git push -u origin main

from flask import Flask, request, redirect, url_for, flash, render_template_string
import re
import math
import secrets
import sqlite3

app = Flask(__name__)
app.secret_key = "your_secret_key_here"

# ---------------- Database ----------------
def init_db():
    conn = sqlite3.connect("passwords.db")
    cursor = conn.cursor()
    cursor.execute('''CREATE TABLE IF NOT EXISTS password_manager (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        password TEXT NOT NULL
                    )''')
    conn.commit()
    conn.close()

# ---------------- Password Functions ----------------
def calculate_entropy(password: str) -> float:
    pool = 0
    if re.search(r"[a-z]", password): pool += 26
    if re.search(r"[A-Z]", password): pool += 26
    if re.search(r"\d", password): pool += 10
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password): pool += 32
    if pool == 0: return 0
    entropy = len(password) * math.log2(pool)
    return round(entropy, 2)

def check_password_strength(password: str) -> str:
    entropy = calculate_entropy(password)
    if len(password) < 6: return f"Weak ❌ (Too short) | {entropy} bits"
    elif entropy < 28: return f"Weak ❌ | {entropy} bits"
    elif 28 <= entropy < 50: return f"Moderate ⚠️ | {entropy} bits"
    else: return f"Strong ✅ | {entropy} bits"

def generate_strong_password(length=12) -> str:
    alphabet = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*()?"
    return ''.join(secrets.choice(alphabet) for _ in range(length))

# ---------------- HTML Templates ----------------
index_html = """
<!DOCTYPE html>
<html>
<head>
    <title>Password Strength Checker</title>
    <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css">
</head>
<body class="bg-light">
<div class="container mt-5">
    <h2 class="text-center">🔐 Password Strength Checker</h2>
    <form method="POST" class="mt-4">
        <input type="password" name="password" placeholder="Enter password" class="form-control" required>
        <button type="submit" class="btn btn-primary mt-3">Check</button>
    </form>

    {% if result %}
    <div class="alert alert-info mt-4">
        <b>Result:</b> {{ result }}
    </div>

    {% if suggestions %}
    <div class="alert alert-warning">
        <b>Suggestions:</b>
        <ul>
            {% for s in suggestions %}
                <li>{{ s }}</li>
            {% endfor %}
        </ul>
    </div>
    {% endif %}

    {% if suggested_pwd %}
    <div class="alert alert-success">
        <b>Suggested Strong Password:</b> {{ suggested_pwd }}
        <a href="{{ url_for('save', password=suggested_pwd) }}" class="btn btn-sm btn-success">Save</a>
    </div>
    {% endif %}
    {% endif %}

    <a href="{{ url_for('vault') }}" class="btn btn-secondary mt-3">🔑 View Saved Passwords</a>
</div>
</body>
</html>
"""

vault_html = """
<!DOCTYPE html>
<html>
<head>
    <title>Password Vault</title>
    <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css">
</head>
<body class="bg-light">
<div class="container mt-5">
    <h2>🔑 Saved Passwords</h2>
    <ul class="list-group mt-3">
        {% for row in rows %}
        <li class="list-group-item">{{ row[1] }}</li>
        {% endfor %}
    </ul>
    <a href="{{ url_for('index') }}" class="btn btn-primary mt-3">⬅ Back</a>
</div>
</body>
</html>
"""

# ---------------- Routes ----------------
@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        password = request.form["password"]
        result = check_password_strength(password)

        # Suggestions
        suggestions = []
        if not re.search(r"[a-z]", password): suggestions.append("Add lowercase letters")
        if not re.search(r"[A-Z]", password): suggestions.append("Add uppercase letters")
        if not re.search(r"\d", password): suggestions.append("Add numbers")
        if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password): suggestions.append("Add special characters")
        if len(password) < 10: suggestions.append("Make it at least 10 characters long")

        # Weak → suggest strong password
        suggested_pwd = None
        if "Weak" in result:
            suggested_pwd = generate_strong_password()

        return render_template_string(index_html, result=result, suggestions=suggestions, suggested_pwd=suggested_pwd)

    return render_template_string(index_html, result=None)

@app.route("/save/<password>")
def save(password):
    conn = sqlite3.connect("passwords.db")
    cursor = conn.cursor()
    cursor.execute("INSERT INTO password_manager (password) VALUES (?)", (password,))
    conn.commit()
    conn.close()
    flash("Password saved successfully ✅")
    return redirect(url_for("index"))

@app.route("/vault")
def vault():
    conn = sqlite3.connect("passwords.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM password_manager")
    rows = cursor.fetchall()
    conn.close()
    return render_template_string(vault_html, rows=rows)

# ---------------- Run ----------------
if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=5000, debug=True)
