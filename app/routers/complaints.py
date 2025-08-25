from fastapi import APIRouter, UploadFile, File, Form
from fastapi.responses import JSONResponse
from app.services.complaint_handler import save_complaint, get_all_complaints
from app.services.image_classifier import classify_image_from_bytes
from app.services.audio_transcriber import transcribe_audio
from app.services.text_classifier import classify_text
from app.models.complaint_model import Complaint
import shutil
import os
import uuid

router = APIRouter()

UPLOAD_DIR = "uploaded_files"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@router.post("/register")
async def register_complaint(
    prn_number: str = Form(...),
    name: str = Form(...),
    contact: str = Form(...),
    description: str = Form(None),
    image: UploadFile = File(None),
    audio: UploadFile = File(None)
):
    image_path = None
    audio_path = None
    transcribed_text = None
    complaint_type = "general"

    # Handle image and classify directly
    if image:
        img_bytes = await image.read()
        image_filename = f"{uuid.uuid4()}_{image.filename}"
        image_path = os.path.join(UPLOAD_DIR, image_filename)
        with open(image_path, "wb") as f:
            f.write(img_bytes)
        complaint_type = classify_image_from_bytes(img_bytes)

    # Handle audio: Save + transcribe
    if audio:
        audio_filename = f"{uuid.uuid4()}_{audio.filename}"
        audio_path = os.path.join(UPLOAD_DIR, audio_filename)
        with open(audio_path, "wb") as f:
            shutil.copyfileobj(audio.file, f)
        transcribed_text = transcribe_audio(audio_path)

    # If image is not present, classify based on description + transcribed text
    if not image:
        combined_text = " ".join(filter(None, [description, transcribed_text])).strip()
        if combined_text:
            complaint_type = classify_text(combined_text)

    # Create Complaint object
    complaint = Complaint(
        prn_number=prn_number,
        name=name,
        contact=contact,
        description=description,
        complaint_type=complaint_type,
        image_path=image_path,
        audio_path=audio_path,
        transcribed_text=transcribed_text
    )

    # Save and respond
    saved_complaint = save_complaint(complaint.dict())

    return JSONResponse(content={
        "message": "Complaint registered successfully",
        "complaint_type": complaint_type,
        "saved": saved_complaint
    })


@router.get("/complaints/all")
def fetch_all_complaints():
    complaints = get_all_complaints()
    return {"complaints": complaints}