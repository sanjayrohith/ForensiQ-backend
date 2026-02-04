from fastapi import APIRouter, UploadFile, File
from app.services.metadata import analyze_metadata
from app.services.visual import analyze_visual
from app.services.linguistic import analyze_linguistic
from app.services.aggregator import aggregate_results
from app.utils.file_utils import save_upload

router = APIRouter()

@router.post("/analyze")
async def analyze_document(file: UploadFile = File(...)):
    file_path = save_upload(file)

    metadata_result = analyze_metadata(file_path)
    visual_result = analyze_visual(file_path)
    linguistic_result = analyze_linguistic(file_path)

    final_report = aggregate_results(
        metadata_result,
        visual_result,
        linguistic_result
    )

    return final_report
