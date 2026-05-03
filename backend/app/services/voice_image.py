from PIL import Image
import io

def analyze_voice_query(filename: str):
    return {
        "filename": filename,
        "transcript": "Voice transcription placeholder: user asked a health-related question.",
        "answer": "Please describe symptoms clearly and consult a doctor for severe symptoms."
    }

def analyze_health_image(file_bytes: bytes):
    try:
        image = Image.open(io.BytesIO(file_bytes))
        width, height = image.size
        return {
            "status": "processed",
            "width": width,
            "height": height,
            "analysis": "Image received successfully. Educational placeholder only; not a medical diagnosis."
        }
    except Exception:
        return {
            "status": "failed",
            "analysis": "Could not process image. Upload a valid PNG/JPG image."
        }
