from openai import OpenAI
from base.models import Query, EditedContent, FormattedArticle
from dotenv import load_dotenv
import os
import requests
import random


load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
 
def openai_agent(model="gpt-4.1-mini", text_format=None, system_prompt=None, user_prompt=None):

    response = client.responses.parse(
        model=model,
        input=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        text_format=text_format,
    )
    return response.output_parsed



async def perplexity_function(query):
    """Web search function using Perplexity API"""
    try:
        url = "https://api.perplexity.ai/chat/completions"
        headers = {
            "Authorization": f"Bearer {os.environ.get('PERPLEXITY_API_KEY')}",
            "Content-Type": "application/json"
        }
        payload = {"model": "sonar", "messages": [{"role": "user", "content": query}]}
        response = requests.post(url, headers=headers, json=payload)
        return response.json()["choices"][0]['message']['content']
    except Exception as e:
        return f"Web search is currently unavailable: {str(e)}"


def generate_unsplash_image_url(keywords, width=800, height=600):
    """Generate Unsplash image URL based on keywords"""
    # Common Unsplash photo IDs for different categories
    image_ids = {
        'technology': ['1559757148-5c350d0d3c56', '1576091160399-112ba8d25d1f', '1559757175-0eb30cd8c063'],
        'healthcare': ['1582750433449-648ed127bb54', '1559757148-5c350d0d3c56', '1576091160399-112ba8d25d1f'],
        'ai': ['1559757148-5c350d0d3c56', '1576091160399-112ba8d25d1f', '1559757175-0eb30cd8c063'],
        'medical': ['1582750433449-648ed127bb54', '1576091160399-112ba8d25d1f', '1559757148-5c350d0d3c56'],
        'science': ['1559757148-5c350d0d3c56', '1576091160399-112ba8d25d1f', '1559757175-0eb30cd8c063'],
        'research': ['1559757148-5c350d0d3c56', '1576091160399-112ba8d25d1f', '1559757175-0eb30cd8c063'],
        'data': ['1559757148-5c350d0d3c56', '1576091160399-112ba8d25d1f', '1559757175-0eb30cd8c063'],
        'innovation': ['1559757148-5c350d0d3c56', '1576091160399-112ba8d25d1f', '1559757175-0eb30cd8c063']
    }
    
    # Find matching category or use default
    selected_ids = image_ids.get('technology', image_ids['technology'])
    for keyword in keywords.lower().split():
        if keyword in image_ids:
            selected_ids = image_ids[keyword]
            break
    
    # Select random image ID
    image_id = random.choice(selected_ids)
    
    # Generate Unsplash URL
    return f"https://images.unsplash.com/photo-{image_id}?ixlib=rb-4.0.3&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D&auto=format&fit=crop&w={width}&q=80"


def generate_banner_image_url(keywords):
    """Generate banner image URL (wider format)"""
    return generate_unsplash_image_url(keywords, width=2070, height=600)


def generate_content_image_urls(keywords, count=3):
    """Generate multiple content image URLs"""
    return [generate_unsplash_image_url(keywords, width=800, height=600) for _ in range(count)]


def editor_agent(content):
    """Editor Agent - Editing & Quality Control"""
    from base.promts import editor_system_prompt
    
    editor_user_prompt = f"""
    Aşağıdaki makale içeriğini düzenle ve kalite kontrolü yap:
    
    İçerik: {content}
    
    Lütfen düzenlenmiş içeriği ve yaptığın iyileştirmeleri detaylı olarak açıkla.
    """
    
    return openai_agent(
        text_format=EditedContent,
        system_prompt=editor_system_prompt,
        user_prompt=editor_user_prompt
    )


def formatter_agent(edited_content):
    """Formatter Agent - Medium Formatting"""
    from base.promts import formatter_system_prompt
    
    formatter_user_prompt = f"""
    Aşağıdaki düzenlenmiş makale içeriğini Medium platformu için formatla:
    
    Düzenlenmiş İçerik: {edited_content}
    
    Lütfen markdown formatında nihai makaleyi ve tüm önerileri hazırla.
    """
    
    return openai_agent(
        text_format=FormattedArticle,
        system_prompt=formatter_system_prompt,
        user_prompt=formatter_user_prompt
    )




    