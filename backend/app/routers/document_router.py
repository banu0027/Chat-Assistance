from fastapi import APIRouter

from app.schemas.document import (
    WebsiteChatRequest,
    WebsiteChatResponse
)

from app.services.website_service import extract_website_text

router = APIRouter(
    prefix="/document",
    tags=["Document"]
)


@router.post("/website", response_model=WebsiteChatResponse)
def website_chat(request: WebsiteChatRequest):

    website_text = extract_website_text(
        str(request.url)
    )

    return WebsiteChatResponse(
        answer=f"Website content extracted successfully. Total characters: {len(website_text)}"
    )