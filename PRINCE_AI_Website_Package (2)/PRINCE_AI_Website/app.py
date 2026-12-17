import os
import io
import requests
from flask import Flask, render_template, request, jsonify
from PIL import Image, ImageEnhance, ImageFilter

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 8 * 1024 * 1024

OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://127.0.0.1:11434")
MODEL = os.getenv("OLLAMA_MODEL", "qwen2.5:1.5b")

SYSTEM_PROMPT = """You are PRINCE AI, a helpful bilingual assistant.
Help with Multimedia Production L3/L4, photography, video, sound, animation,
graphic design, translation between English and Kinyarwanda, coding and creative projects.
Explain step by step and use clear English or Kinyarwanda as appropriate.
You are powered by a Qwen model through Ollama. Do not claim to be another company or model.
"""

@app.get("/")
def home():
    return render_template("index.html")

@app.post("/chat")
def chat():
    data = request.get_json(force=True)
    message = (data.get("message") or "").strip()
    if not message:
        return jsonify(error="Andika ubutumwa mbere."), 400
    try:
        response = requests.post(
            f"{OLLAMA_BASE_URL.rstrip('/')}/api/chat",
            json={"model": MODEL, "stream": False,
                  "messages": [{"role": "system", "content": SYSTEM_PROMPT},
                               {"role": "user", "content": message}]},
            timeout=120
        )
        response.raise_for_status()
        answer = response.json().get("message", {}).get("content", "")
        return jsonify(reply=answer)
    except requests.RequestException:
        return jsonify(error="AI ntiyabonetse. Reba niba Ollama ikora kandi OLLAMA_BASE_URL yateguwe neza."), 503

@app.post("/edit-photo")
def edit_photo():
    photo = request.files.get("photo")
    if not photo:
        return jsonify(error="Hitamo ifoto."), 400
    try:
        image = Image.open(photo.stream).convert("RGB")
        brightness = float(request.form.get("brightness", 1))
        contrast = float(request.form.get("contrast", 1))
        image = ImageEnhance.Brightness(image).enhance(max(0.2, min(brightness, 2.0)))
        image = ImageEnhance.Contrast(image).enhance(max(0.2, min(contrast, 2.0)))
        output = io.BytesIO()
        image.save(output, format="JPEG", quality=90)
        from flask import send_file
        output.seek(0)
        return send_file(output, mimetype="image/jpeg", as_attachment=True,
                         download_name="prince_ai_edited.jpg")
    except Exception:
        return jsonify(error="Ntibyashobotse guhindura iyo foto. Gerageza JPEG cyangwa PNG."), 400

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "5000")), debug=False)
