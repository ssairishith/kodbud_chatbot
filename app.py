from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import os

app = Flask(__name__, static_folder='.', static_url_path='')
CORS(app)

# Get the directory where this script is located
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

def get_bot_response(user_message):
    """
    Simple chatbot logic using if-elif statements
    """
    msg = user_message.lower().strip()
    
    # Menu options
    if msg == '1':
        return 'Kodbud Solutions is a future-focused tech company offering internships and development services in Web, App, AI, and Data Science.'
    elif msg == '2':
        return 'We provide:\n• Web Development\n• App Development\n• Digital Marketing'
    elif msg == '3':
        return 'We offer hands-on internships with live projects, mentorship, remote flexibility, and certification.'
    elif msg == '4':
        return 'You can contact us at contact@kodbud.in'
    elif msg == '5':
        return 'We provide real-world exposure, expert mentorship, portfolio-building projects, and flexible internships.'
    
    # Related keywords
    elif 'about' in msg or 'who' in msg or 'kodbud' in msg:
        return 'Kodbud Solutions is a future-focused tech company offering internships and development services in Web, App, AI, and Data Science.'
    elif 'service' in msg or 'provide' in msg or 'offer' in msg:
        return 'We provide:\n• Web Development\n• App Development\n• Digital Marketing'
    elif 'internship' in msg or 'intern' in msg:
        return 'We offer hands-on internships with live projects, mentorship, remote flexibility, and certification.'
    elif 'contact' in msg or 'email' in msg or 'phone' in msg:
        return 'You can contact us at contact@kodbud.in'
    elif 'why' in msg or 'why us' in msg or 'best' in msg:
        return 'We provide real-world exposure, expert mentorship, portfolio-building projects, and flexible internships.'
    elif 'web' in msg or 'website' in msg:
        return 'We build responsive and scalable websites tailored for business growth.'
    elif 'app' in msg or 'mobile' in msg:
        return 'We develop Android and iOS apps with modern features.'
    elif 'marketing' in msg or 'seo' in msg:
        return 'Our marketing services include SEO, Social Media Marketing, and PPC campaigns.'
    elif 'certificate' in msg or 'cert' in msg:
        return 'Yes! Certificates are provided after successful internship completion.'
    elif 'hello' in msg or 'hi' in msg or 'hey' in msg:
        return 'Hello! Welcome to Kodbud Solutions. How can I help you today?'
    elif 'thanks' in msg or 'thank you' in msg or 'ty' in msg:
        return 'You\'re welcome! Feel free to ask anything else.'
    
    
    else:
        return 'Sorry, I didn\'t understand that. Please choose 1-5 or ask about services, internships, or contact.'


@app.route('/')
def index():
    """Serve the main HTML file"""
    return send_from_directory(BASE_DIR, 'index.html')


@app.route('/particles.js/<path:filename>')
def serve_particles_js(filename):
    """Serve particles.js files"""
    return send_from_directory(os.path.join(BASE_DIR, 'particles.js'), filename)


@app.route('/particles.json')
def serve_particles_config():
    """Serve particles.json configuration"""
    return send_from_directory(BASE_DIR, 'particles.json')


@app.route('/api/chat', methods=['POST'])
def chat():
    try:
        data = request.get_json()
        user_message = data.get('message', '').strip()
        
        if not user_message:
            return jsonify({'error': 'Empty message'}), 400
        
        bot_response = get_bot_response(user_message)
        
        return jsonify({
            'success': True,
            'response': bot_response
        }), 200
    
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


# Also serve other static files
@app.route('/<path:filename>')
def serve_static(filename):
    """Serve other static files"""
    if filename and os.path.exists(os.path.join(BASE_DIR, filename)):
        return send_from_directory(BASE_DIR, filename)
    return send_from_directory(BASE_DIR, 'index.html')


if __name__ == '__main__':
    print('=' * 50)
    print('Starting Kodbud Chatbot Server...')
    print('=' * 50)
    print('Open your browser: http://localhost:5000')
    print('=' * 50)
    app.run(debug=True, host='localhost', port=5000, extra_files=[os.path.join(BASE_DIR, 'index.html')])

