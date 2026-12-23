from pydantic import BaseModel, ConfigDict, Field


class ChatRequest(BaseModel):

    model_config = ConfigDict(str_strip_whitespace=True)

    filename: str = Field(
        min_length=1,
        description="Document filename is required."
    )

    question: str = Field(
        min_length=1,
        description="Question cannot be empty."
    )