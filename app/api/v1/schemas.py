from pydantic import BaseModel
from typing import List, Optional

class OCRBox(BaseModel):
    text: str
    confidence: float
    box: List[List[int]]  # [[x1,y1], [x2,y2], ...]

class OCRResponse(BaseModel):
    status: str
    data: List[OCRBox]