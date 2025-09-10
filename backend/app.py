from flask import Flask, request, jsonify
from flask_cors import CORS
import os
from ocr_pipeline.ocr_processor import OCRProcessor
from ocr_pipeline.pii_detector import PIIDetector
from ocr_pipeline.redactor import Redactor

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

app = Flask(__name__)
CORS(app)

ocr = OCRProcessor()
pii = PIIDetector()
redactor = Redactor()

@app.route("/upload", methods=["POST"])
def upload_file():
    if "file" not in request.files:
        return jsonify({"error": "No file provided"}), 400

    file = request.files["file"]
    filepath = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(filepath)

    # OCR
    text = ocr.extract_text(filepath)

    # Detect PII
    pii_entities = pii.detect(text)

    # Redact
    redacted_text = redactor.redact(text, pii_entities)

    return jsonify({
        "original_text": text,
        "pii_entities": pii_entities,
        "redacted_text": redacted_text
    })

if __name__ == "__main__":
    app.run(port=5000, debug=True)


