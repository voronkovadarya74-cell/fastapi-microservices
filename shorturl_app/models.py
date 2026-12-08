from pydantic import BaseModel, HttpUrl


class URLCreate(BaseModel):
    url: HttpUrl


class URLResponse(BaseModel):
    short_id: str
    original_url: str


class URLStats(BaseModel):
    short_id: str
    original_url: str
    created_at: str
    clicks: int