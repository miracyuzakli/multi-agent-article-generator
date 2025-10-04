import asyncio
from base.promts import (
    query_system_prompt, content_system_prompt, editor_system_prompt, formatter_system_prompt,
    query_user_prompt, content_user_prompt, editor_user_prompt, formatter_user_prompt,
    image_validation_system_prompt, image_validation_user_prompt
)
from base.agents import openai_agent, perplexity_function, generate_banner_image_url, generate_content_image_urls
from base.models import Query, Content, EditedContent, FormattedArticle, ImageValidation





async def main():
    # Agent 1: Query Generator Agent
    keys = ["artificial intelligence", "business automation", "AI transformation", "digital strategy", "enterprise AI"]
    custom_prompt = "Yapay zekânın iş dünyasında otomasyon, karar alma süreçleri ve dijital dönüşüm üzerindeki etkilerini; şirketlerin rekabet avantajı elde etme yolları ve gelecekteki organizasyonel yapılar açısından analiz et."

    keys = ["artificial general intelligence", "human-AI collaboration", "cognitive augmentation", "AI evolution", "future of intelligence"]
    custom_prompt = "Yapay genel zekâ (AGI) kavramını, insan zekâsı ile AI arasındaki etkileşimi, bilişsel kapasitenin yapay zekâyla birleştiği senaryoları ve insanlığın geleceği üzerindeki olası etkilerini incele."


    

    query_prompt = query_user_prompt.format(keys=keys, custom_prompt=custom_prompt)

    query_agent = openai_agent(
        text_format=Query, 
        system_prompt=query_system_prompt, 
        user_prompt=query_prompt
    )
    
    # Web Search
    perplexity_results = await perplexity_function(query_agent.query)
    
    # Agent 2: Content Generator Agent
    content_prompt = content_user_prompt.format(search_results=perplexity_results)
    
    content_agent = openai_agent(
        text_format=Content, 
        system_prompt=content_system_prompt, 
        user_prompt=content_prompt
    )

    # Agent 3: Editor Agent
    editor_prompt = editor_user_prompt.format(content=content_agent.content)
    
    editor_agent = openai_agent(
        text_format=EditedContent,
        system_prompt=editor_system_prompt,
        user_prompt=editor_prompt
    )  

    # Generate images based on keywords
    keywords = " ".join(keys)
    banner_image = generate_banner_image_url(keywords)
    content_images = generate_content_image_urls(keywords, count=3)
    
    # Agent 4: Formatter Agent
    formatter_prompt = formatter_user_prompt.format(edited_content=editor_agent.edited_content, keyword=keywords)
    
    formatter_agent = openai_agent(
        text_format=FormattedArticle,
        system_prompt=formatter_system_prompt,
        user_prompt=formatter_prompt
    )
    
    # Agent 5: Image Validation Agent
    image_validation_prompt = image_validation_user_prompt.format(
        article_topic=editor_agent.title,
        keywords=keywords,
        banner_image=banner_image,
        content_images=content_images
    )
    
    image_validator = openai_agent(
        text_format=ImageValidation,
        system_prompt=image_validation_system_prompt,
        user_prompt=image_validation_prompt
    )
    
    # Update formatter agent with validated images
    formatter_agent.banner_image = image_validator.banner_image
    formatter_agent.images = image_validator.content_images
    
    # References are now generated dynamically by the formatter agent based on content

    # Save the final article
    with open(f"articles/{editor_agent.title}.md", "w") as f:
        f.write(formatter_agent.markdown_content)


if __name__ == "__main__":
    asyncio.run(main())