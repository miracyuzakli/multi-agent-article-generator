from pydantic import BaseModel
from datetime import datetime


class Query(BaseModel):
    query: str

class Content(BaseModel):
    content: str



class EditedContent(BaseModel):
    title: str
    edited_content: str
    grammar_notes: str
    fluency_notes: str
    seo_optimization: str
    medium_adaptation: str

class FormattedArticle(BaseModel):
    markdown_content: str
    visual_suggestions: str
    tag_suggestions: list[str]
    meta_description: str
    final_article: str
    references: list[str]
    images: list[str]
    banner_image: str

class ImageValidation(BaseModel):
    banner_image: str
    content_images: list[str]
    validation_notes: str
    replacement_reason: str

    
