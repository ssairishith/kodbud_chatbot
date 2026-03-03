# Kodbud Solutions Chatbot Website

A modern, interactive chatbot website for Kodbud Solutions with particle background animation.

## 🚀 Quick Start (Local Development)

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd <project-folder>
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the server**
   ```bash
   python app.py
   ```

4. **Open in browser**
   ```
   http://localhost:5000
   ```

### Alternative: Using run.bat (Windows)
```bash
run.bat
```

---

## 📦 Deployment Guide

### Option 1: Heroku

1. **Create a Procfile** (already included)
   ```
   web: python app.py
   ```

2. **Login to Heroku**
   ```bash
   heroku login
   ```

3. **Create Heroku app**
   ```bash
   heroku create kodbud-chatbot
   ```

4. **Deploy**
   ```bash
   git add .
   git commit -m "Initial deployment"
   git push heroku main
   ```

5. **Open the app**
   ```bash
   heroku open
   ```

### Option 2: Render

1. Push your code to GitHub
2. Go to [Render Dashboard](https://dashboard.render.com)
3. Create a new Web Service
4. Configure:
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `python app.py`
   - Python Version: 3.8+

### Option 3: Railway

1. Push your code to GitHub
2. Go to [Railway](https://railway.app)
3. Create a new project from GitHub
4. Add environment variable: `PORT=5000`
5. Deploy

### Option 4: PythonAnywhere

1. Go to [PythonAnywhere](https://www.pythonanywhere.com)
2. Upload your files
3. Open a bash console
4. Create virtualenv and install requirements
5. Configure WSGI file
6. Reload the app

---

## 📁 Project Structure

```
kodbud-chatbot/
├── app.py                 # Flask backend application
├── index.html             # Frontend HTML
├── particles.json         # Particle animation config
├── particles.js/          # Particle animation library
│   └── particles.min.js  # Minified particles.js
├── requirements.txt      # Python dependencies
├── run.bat              # Windows startup script
├── Procfile             # Heroku deployment config
└── README.md            # This file
```

---

## 🔧 Configuration

### Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `PORT` | Server port | `5000` |
| `FLASK_ENV` | Flask environment | `development` |
| `DEBUG` | Debug mode | `True` |

### Changing the Logo

The logo is loaded from: `https://kodbud.in/assets/logo.png`

To change it, edit `index.html` and replace the logo URL:
```html
<img src="YOUR_LOGO_URL" alt="Logo">
```

### Customizing Particles

Edit `particles.json` to change:
- Particle color, size, number
- Animation speed
- Connection lines
- Mouse interactions

---

## 🐛 Troubleshooting

### Port Already in Use
```bash
# Find and kill the process
netstat -ano | findstr :5000
taskkill /PID <PID> /F
```

### CORS Errors
The app includes Flask-CORS. If you still face issues, check that your frontend API URL matches the backend.

### Static Files Not Loading
Ensure you're running the app from the project directory. Flask needs to find the static files.

---

## 📝 License

Proprietary - Kodbud Solutions

---

## 👤 Support

For issues or questions, contact: contact@kodbud.in

