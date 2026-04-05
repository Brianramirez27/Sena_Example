from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime
import re


def slugify(text: str) -> str:
    text = text.lower().strip()
    text = re.sub(r'[^\w\s-]', '', text)
    text = re.sub(r'[\s_-]+', '-', text)
    return text


class StatusBase(BaseModel):
    status_name: str
    status_description: Optional[str] = None
    status_color_code: Optional[str] = None


class StatusCreate(StatusBase):
    pass


class StatusOut(StatusBase):
    status_id: int

    class Config:
        from_attributes = True


class BrandBase(BaseModel):
    brand_name: str = Field(..., min_length=1, max_length=255)
    brand_status_id: int
    brand_slug: Optional[str] = None

    def model_post_init(self, __context):
        if not self.brand_slug:
            object.__setattr__(self, 'brand_slug', slugify(self.brand_name))


class BrandCreate(BrandBase):
    pass


class BrandUpdate(BaseModel):
    brand_name: Optional[str] = Field(None, min_length=1, max_length=255)
    brand_status_id: Optional[int] = None
    brand_slug: Optional[str] = None


class BrandOut(BrandBase):
    brand_id: int
    brand_created_at: Optional[datetime] = None
    brand_updated_at: Optional[datetime] = None
    status: Optional[StatusOut] = None

    class Config:
        from_attributes = True
