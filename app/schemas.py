from pydantic import BaseModel, ConfigDict, Field
from datetime import datetime


class SiteCreate(BaseModel):
    url: str = Field(max_length=2048)
    name: str = Field(max_length=30)

class SiteRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    url: str
    name: str
    created_at: datetime