# This is routers/image_classifier.py

from fastapi import APIRouter, File, UploadFile, HTTPException
from app.services.image_classifier import classify_image_from_bytes

router = APIRouter()

@router.post("/classify-image")
async def classify_image(file: UploadFile = File(...)):
    try:
        contents = await file.read()
        predicted_label = classify_image_from_bytes(contents)
        return {"filename": file.filename, "predicted_label": predicted_label}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
