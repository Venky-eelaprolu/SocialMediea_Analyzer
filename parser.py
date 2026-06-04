from pydantic import BaseModel, Field


class PostAnalysis(BaseModel):
    tone: str = Field(
        description="Tone of the social media post"
    )

    intent: str = Field(
        description="Intent of the social media post"
    )

    communication_style: str = Field(
        description="Communication style of the post"
    )

    summary: str = Field(
        description="Short summary of the post"
    )