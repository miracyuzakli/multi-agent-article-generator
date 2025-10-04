# Multi-Agent Article Generator

This project is an advanced system that generates articles automatically using AI agents. Five different AI agents with specialized expertise work collaboratively to produce high-quality, well-researched, and formatted articles.

## 🚀 Features

- **5 Expert AI Agents**: Each specialized in different tasks
- **Web Research**: Current information gathering with Perplexity API
- **Visual Integration**: Automatic image selection with Unsplash API
- **Quality Control**: Editing and validation processes
- **Medium Format**: Platform-optimized output
- **Multi-language Support**: Turkish and English article generation

## 🏗️ System Architecture

### AI Agents

1. **Query Generator Agent** - Search query creation
2. **Content Generator Agent** - Article content generation
3. **Editor Agent** - Editing and quality control
4. **Formatter Agent** - Medium format conversion
5. **Image Validation Agent** - Image validation and selection

### Data Models

- `Query`: Search query
- `Content`: Raw article content
- `EditedContent`: Edited content
- `FormattedArticle`: Formatted article
- `ImageValidation`: Image validation

## 📋 Requirements

### Python Version
- Python 3.8+

### Dependencies
```
openai==2.1.0
pydantic==2.11.9
python-dotenv==1.1.1
requests==2.32.5
duckduckgo_search==8.1.1
```

### API Keys
You need to define the following API keys in your `.env` file:

```env
OPENAI_API_KEY=your_openai_api_key_here
PERPLEXITY_API_KEY=your_perplexity_api_key_here
```

## 🛠️ Installation

1. **Clone the repository:**
```bash
git clone <repository-url>
cd multi-agent-article-generator
```

2. **Create virtual environment:**
```bash
python -m venv env
source env/bin/activate  # Linux/Mac
# or
env\Scripts\activate  # Windows
```

3. **Install dependencies:**
```bash
pip install -r requirements.txt
```

4. **Set up API keys:**
```bash
cp .env.example .env
# Edit .env file and add your API keys
```

## 🚀 Usage

### Basic Usage

```bash
python main.py
```

### Customization

You can customize the article topic by modifying the following parameters in `main.py`:

```python
# Keywords
keys = ["artificial intelligence", "business automation", "AI transformation"]

# Custom prompt
custom_prompt = "Analyze the impact of artificial intelligence on business world."
```

## 📁 Project Structure

```
multi-agent-article-generator/
├── main.py                 # Main execution file
├── requirements.txt        # Python dependencies
├── base/                   # Core modules
│   ├── agents.py          # AI agents and functions
│   ├── models.py          # Pydantic data models
│   └── promts.py          # AI prompt templates
├── articles/              # Generated articles
│   └── *.md              # Markdown formatted articles
└── env/                   # Python virtual environment
```

## 🔧 Configuration

### Article Settings

- **Length**: 1500-2500 words
- **Format**: Optimized for Medium platform
- **Images**: 1 banner + 2-4 content images
- **References**: 5-12 academic sources

### AI Model Settings

- **Model**: GPT-4.1-mini (default)
- **Temperature**: Default settings
- **Max Tokens**: Model limits

## 📊 Output Format

Generated articles have the following features:

- **Markdown format** compatible with Medium
- **Banner image** below the title
- **Content images** strategically placed
- **Academic references** at the end of the article
- **SEO optimization** with meta descriptions
- **Tag suggestions** for Medium

## 🎯 Example Use Cases

1. **Technology Articles**: AI, blockchain, IoT topics
2. **Business**: Digital transformation, automation, strategy
3. **Scientific Content**: Research analysis, trend evaluations
4. **Education**: Tutorial and explanatory articles

## 🔍 Troubleshooting

### Common Issues

1. **API Key Error**: Check your `.env` file
2. **Dependency Error**: Run `pip install -r requirements.txt`
3. **Image Loading Error**: Check your internet connection

### Log Control

Error messages are displayed in terminal output. For detailed debugging:

```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License. See the `LICENSE` file for details.

## 🆘 Support

For questions and support:
- Open an issue
- GitHub: [@miracyuzakli](https://github.com/miracyuzakli)
- Documentation: [wiki-link]

## 🔄 Updates

### v1.0.0
- Initial release
- 5-agent system
- Medium format support
- Multi-language article generation

---

**Note**: This system is for educational and research purposes. Please verify the accuracy of generated content.
