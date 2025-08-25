from pydantic import BaseModel
from typing import Optional

class ComplaintBase(BaseModel):
    prn_number: str
    name: str
    contact: str
    description: Optional[str] = None

class Complaint(ComplaintBase):
    complaint_type: str  # e.g., "electrical", "garbage", etc.
    image_path: Optional[str] = None
    audio_path: Optional[str] = None
    transcribed_text: Optional[str] = None
