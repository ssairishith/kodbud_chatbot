# 🤖 Python Chatbot with Particle Animation

## 📋 What You Have

- **app.py** - Python chatbot with simple if-elif logic
- **index.html** - Clean chat UI with particle background animation
- **requirements.txt** - Only 2 packages (Flask, Flask-CORS)
- **particles.js/** - Animated background library
- **run.bat** - Quick start button (Windows)

## ⚡ Quick Start

**Step 1: Install packages**
```bash
pip install -r requirements.txt
```

**Step 2: Start server**
```bash
python app.py
```

**Step 3: Open browser**
```
http://localhost:5000
```

**Done!** 💬

## 🎯 Edit Chatbot Responses

Open `app.py` and edit the `get_bot_response()` function:

```python
def get_bot_response(user_message):
    msg = user_message.lower().strip()
    
    if msg == 'hello':
        return 'Hi there! 👋'
    elif msg == 'help':
        return 'How can I help you?'
    else:
        return 'I don\'t understand'
```

## 🎨 Python Logic (Simple if-elif)

```python
if keyword_here:
    return "Bot response here"
elif another_keyword:
    return "Another response"
else:
    return "Default response"
```

That's it! No classes, no complexity. Pure Python. ✨
