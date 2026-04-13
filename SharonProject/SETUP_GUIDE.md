# 🚀 Quick Setup Guide

## Step 1: Install Ollama

Download from: https://ollama.ai

## Step 2: Pull a Model

Open terminal and run:
```bash
ollama pull mistral
```

Or choose another:
```bash
ollama pull llama2           # Great quality, slower
ollama pull neural-chat      # Good balance
ollama pull orca-mini        # Fast, smaller
```

## Step 3: Start Ollama

```bash
ollama serve
```

Keep this terminal open! It should show:
```
Listening on 127.0.0.1:11434 (version ...)
```

## Step 4: Setup Python Environment

Open **new terminal** in project directory:

```bash
# Create virtual environment
python -m venv venv

# Activate it
venv\Scripts\activate    # Windows
# OR
source venv/bin/activate  # macOS/Linux
```

## Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

## Step 6: Configure (Optional)

Copy and edit `.env`:
```bash
copy .env.example .env
```

Edit `.env` if needed:
```
OLLAMA_MODEL=mistral
OLLAMA_BASE_URL=http://localhost:11434
```

## Step 7: Run It!

```bash
cd src
python main.py
```

## ✅ You're Done!

Watch as 4 AI agents collaborate to create:
- ✓ Content strategy
- ✓ Blog post
- ✓ SEO optimization
- ✓ Social media content

Results saved to: `outputs/`

---

## 🆘 Quick Troubleshooting

**Q: Connection refused error?**
- Make sure Ollama is running in another terminal

**Q: "Model not found" error?**
- Run `ollama pull mistral` (or your chosen model)

**Q: Can't import modules?**
- Did you activate the venv? Run: `venv\Scripts\activate`

**Q: Still having issues?**
- Check detailed README.md for more help

---

**That's it! Ready to automate content creation! 🎉**
