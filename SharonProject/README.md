# Content Marketing Automation with CrewAI

A comprehensive multi-agent system using CrewAI framework with **4 specialized agents** powered by **open source LLMs**. This system automates the entire content creation pipeline from strategy to social media distribution.

## 🎯 Use Case

**Content Marketing Automation** - A team of AI agents collaboratively:
1. **Research and strategize** - Identifies trends, audience needs, and content opportunities
2. **Write compelling content** - Creates engaging, high-quality blog posts
3. **Optimize for SEO** - Ensures content ranks well on search engines
4. **Distribute on social media** - Adapts content for multiple social platforms

## 🤖 The 4 Agents

### 1. **Content Strategist**
- **Role**: Plans comprehensive content strategies
- **Responsibilities**:
  - Market and trend analysis
  - Audience research and insights
  - Content pillar development
  - Publishing strategy and KPIs
- **Tools**: Research tool

### 2. **Content Writer**
- **Role**: Creates engaging, high-quality content
- **Responsibilities**:
  - Blog post writing
  - Narrative development
  - Professional tone matching
  - Compelling headline creation
- **Tools**: None (pure creative writing)

### 3. **SEO Specialist**
- **Role**: Optimizes content for search engines
- **Responsibilities**:
  - Keyword optimization
  - Meta tag creation
  - On-page SEO improvements
  - Technical SEO recommendations
  - FAQ generation
- **Tools**: SEO Analyzer

### 4. **Social Media Manager**
- **Role**: Creates platform-specific social content
- **Responsibilities**:
  - LinkedIn post creation
  - Twitter thread development
  - Instagram caption optimization
  - Facebook community building content
  - TikTok/Reels hooks
  - Content calendar planning
- **Tools**: Social Media Templates

## 🛠️ Tech Stack

- **Framework**: CrewAI 0.46.1 - AI agent orchestration framework
- **LLM Provider**: Ollama (local open source LLMs)
- **Models Supported**:
  - Mistral (recommended - fast & efficient)
  - Llama 2 (powerful, larger model)
  - Neural Chat
  - Starling-LM
  - Others available via Ollama
- **Python**: 3.10+
- **Other Dependencies**: LangChain, Pydantic, RestAPI

## 📋 Prerequisites

### 1. Install Ollama
Download and install Ollama from [ollama.ai](https://ollama.ai)

### 2. Pull an Open Source Model
```bash
# Recommended: Mistral (fast, 7B parameters)
ollama pull mistral

# Alternative options:
ollama pull llama2
ollama pull neural-chat
ollama pull starling-lm
```

### 3. Start Ollama Server
```bash
ollama serve
```
This starts the server on `http://localhost:11434` (default)

## 🚀 Setup & Installation

### 1. Clone/Navigate to Project
```bash
cd c:\Users\Sharon\Desktop\SharonProject
```

### 2. Create Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure Environment
```bash
# Copy the example config
copy .env.example .env

# Edit .env if needed:
# - OLLAMA_MODEL=mistral (or your chosen model)
# - OLLAMA_BASE_URL=http://localhost:11434
# - LLM_TEMPERATURE=0.7
```

## 📄 Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| `OLLAMA_BASE_URL` | `http://localhost:11434` | Ollama server URL |
| `OLLAMA_MODEL` | `mistral` | LLM model name |
| `LLM_TEMPERATURE` | `0.7` | Model creativity (0-1) |
| `LLM_MAX_TOKENS` | `2000` | Max output tokens |
| `PROJECT_NAME` | `ContentMarketing` | Project identifier |
| `OUTPUT_FOLDER` | `./outputs` | Where to save results |

## 🎬 Running the Automation

### Quick Start
```bash
cd src
python main.py
```

The system will:
1. ✓ Initialize 4 agents with open source LLM
2. ✓ Research and develop content strategy
3. ✓ Write compelling blog post (~1500-2000 words)
4. ✓ Optimize for SEO (keywords, meta tags, FAQ)
5. ✓ Create social media variants for 5 platforms
6. ✓ Save all outputs to `outputs/` folder

### Sample Output Structure
```
📁 outputs/
├── 📄 content_marketing_20240113_153045.txt     # Full results
└── 📄 content_marketing_20240113_153045.json    # Structured data
```

## 📊 Workflow Process

The agents execute in **SEQUENTIAL** mode:

```
Content Strategist
       ↓
   (Strategy insights)
       ↓
Content Writer
       ↓
   (Raw content)
       ↓
SEO Specialist
       ↓
   (Optimized content)
       ↓
Social Media Manager
       ↓
   (Multi-platform content)
```

## 🔧 Customization

### Change the Topic/Audience
Edit `src/main.py` in the `main()` function:
```python
topic = "Your Topic Here"
target_audience = "Your Target Audience"
```

### Use Different LLM Model
Edit `.env`:
```
OLLAMA_MODEL=llama2     # or neural-chat, starling-lm, etc.
```

### Adjust Model Parameters
Edit `.env`:
```
LLM_TEMPERATURE=0.5     # Lower = more focused, Higher = more creative
LLM_MAX_TOKENS=3000     # Increase for longer outputs
```

### Modify Agent Instructions
Edit `config/agents.py` - Update the `backstory` and `goal` fields for any agent

### Customize Tasks
Edit `config/tasks.py` - Modify the `description` and `expected_output` fields

## 🧪 Testing & Debugging

### 1. Verify Ollama is Running
```bash
curl http://localhost:11434/api/tags
```

### 2. Test Model Pull
```bash
ollama pull mistral
ollama list              # Shows all pulled models
```

### 3. Debug Mode
Set verbose=True in `src/main.py` line 156 - Already enabled by default

### 4. Check Logs
Look at `outputs/` folder for complete results and logs

## 📈 Performance Tips

- **Faster execution**: Use smaller models (Mistral 7B)
- **Better quality**: Use larger models (Llama 2 70B) - slower but better
- **Parallel execution**: Modify `Process.SEQUENTIAL` to `Process.HIERARCHICAL` (advanced)
- **Model optimization**: Reduce `LLM_MAX_TOKENS` for faster throughput

## 🐛 Troubleshooting

### Error: "Connection refused at localhost:11434"
```bash
# Solution: Start Ollama server
ollama serve
```

### Error: "Model not found"
```bash
# Solution: Pull the model
ollama pull mistral
```

### Error: "LangChain import error"
```bash
# Solution: Install langchain-community
pip install langchain-community
```

### Slow performance
- Use smaller model: `ollama pull orca-mini` (3B parameters)
- Reduce `LLM_MAX_TOKENS` in `.env`
- Ensure Ollama has adequate system resources

## 🎓 Learning Resources

- **CrewAI Docs**: https://docs.crewai.com
- **Ollama Models**: https://ollama.ai/library
- **Agent Framework**: Understanding AI agent architecture
- **Prompt Engineering**: How agents structure tasks

## 📝 Project Structure

```
SharonProject/
├── src/
│   └── main.py                 # Main automation script
├── config/
│   ├── agents.py              # Agent definitions
│   └── tasks.py               # Task definitions
├── tools.py                    # Agent tools & utilities
├── requirements.txt            # Python dependencies
├── .env.example               # Example configuration
├── README.md                  # This file
└── outputs/                   # Generated content (auto-created)
```

## 🚀 Next Steps

1. **Experiment with different topics** - Test various domains
2. **Customize agent instructions** - Make them more domain-specific
3. **Add more tools** - Integrate real APIs (Google Search, Wikipedia, etc.)
4. **Scale to production** - Deploy as a web service
5. **Evaluate outputs** - Create quality metrics and feedback loops

## 📄 License

This project is provided as-is for educational and demonstration purposes.

## ❓ FAQ

**Q: Do I need an API key?**
A: No! Everything runs locally with open source models.

**Q: How much disk space do I need?**
A: Models are 3-70GB depending on size. Mistral is ~5GB.

**Q: Can I use different LLMs?**
A: Yes! Any model available on Ollama works.

**Q: How long does content generation take?**
A: 5-30 minutes depending on model size and hardware.

**Q: Can I run this on GPU?**
A: Yes! Ollama automatically uses GPU if available.

---

**Happy automating! 🚀**
