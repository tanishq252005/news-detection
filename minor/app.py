from flask import Flask, render_template, request, jsonify, redirect, url_for
from werkzeug.utils import secure_filename
import os
import docx
import PyPDF2
from PIL import Image
import pytesseract

app = Flask(__name__)
app.secret_key = "secret123"

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

users = {"admin": "123"}


# ---------- Extract text from any file ----------
def extract_text(filepath):
    ext = filepath.split(".")[-1].lower()

    if ext == "txt":
        with open(filepath, "r", encoding="utf-8", errors="ignore") as f:
            return f.read()

    elif ext == "pdf":
        text = ""
        with open(filepath, "rb") as f:
            reader = PyPDF2.PdfReader(f)
            for page in reader.pages:
                text += page.extract_text() or ""
        return text

    elif ext == "docx":
        doc = docx.Document(filepath)
        return "\n".join([p.text for p in doc.paragraphs])

    elif ext in ("png", "jpg", "jpeg"):
        img = Image.open(filepath)
        return pytesseract.image_to_string(img)

    else:
        return ""


# ---------- Fake News Detector (Dummy Model) ----------
def fake_news_detector(text):
    if "modi" in text.lower():
        return "Possibly Fake"
    return "Looks Real"


# ---------- AI Detector (Dummy Model) ----------
def ai_detector(text):
    if len(text.split()) > 40:
        return "Likely AI Generated"
    return "Human-like"


# ---------- ROUTES ----------
@app.route("/")
def home():
    return redirect("/login")


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        user = request.form["username"]
        pwd = request.form["password"]

        if user in users and users[user] == pwd:
            return redirect("/dashboard")
        else:
            return render_template("login.html", error="Invalid username or password")

    return render_template("login.html")


@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")


# ---------- Text-based API ----------
@app.route("/fake-news", methods=["POST"])
def fake_api():
    data = request.json
    text = data.get("text", "")
    return jsonify({"result": fake_news_detector(text)})


@app.route("/ai-detector", methods=["POST"])
def ai_api():
    data = request.json
    text = data.get("text", "")
    return jsonify({"result": ai_detector(text)})


# ---------- FILE UPLOAD API ----------
@app.route("/upload-file", methods=["POST"])
def upload_file():
    if "file" not in request.files:
        return jsonify({"error": "No file uploaded"}), 400

    file = request.files["file"]
    filename = secure_filename(file.filename)
    filepath = os.path.join(app.config["UPLOAD_FOLDER"], filename)
    file.save(filepath)

    extracted = extract_text(filepath)

    if extracted.strip() == "":
        return jsonify({"error": "Could not extract text"}), 400

    return jsonify({
        "fake_result": fake_news_detector(extracted),
        "ai_result": ai_detector(extracted),
        "text": extracted[:1500]  # return preview
    })


if __name__ == "__main__":
    app.run(debug=True)
