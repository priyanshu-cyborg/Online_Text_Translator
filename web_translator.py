"""
Web-based Language Translation Tool
Using Flask and modern web interface
"""

from flask import Flask, render_template, request, jsonify
import requests
import json
from deep_translator import GoogleTranslator
import os

app = Flask(__name__)

LANGUAGES = {
    'English': 'en',
    'Spanish': 'es',
    'French': 'fr',
    'German': 'de',
    'Italian': 'it',
    'Portuguese': 'pt',
    'Russian': 'ru',
    'Japanese': 'ja',
    'Korean': 'ko',
    'Chinese (Simplified)': 'zh-cn',
    'Chinese (Traditional)': 'zh-tw',
    'Arabic': 'ar',
    'Hindi': 'hi',
    'Bengali': 'bn',
    'Urdu': 'ur',
    'Turkish': 'tr',
    'Dutch': 'nl',
    'Swedish': 'sv',
    'Norwegian': 'no',
    'Danish': 'da',
    'Finnish': 'fi',
    'Polish': 'pl',
    'Czech': 'cs',
    'Hungarian': 'hu',
    'Romanian': 'ro',
    'Bulgarian': 'bg',
    'Greek': 'el',
    'Hebrew': 'he',
    'Thai': 'th',
    'Vietnamese': 'vi',
    'Indonesian': 'id',
    'Malay': 'ms',
    'Filipino': 'tl',
    'Swahili': 'sw',
    'Persian': 'fa',
    'Ukrainian': 'uk',
    'Slovak': 'sk',
    'Croatian': 'hr',
    'Serbian': 'sr',
    'Slovenian': 'sl',
    'Estonian': 'et',
    'Latvian': 'lv',
    'Lithuanian': 'lt',
    'Icelandic': 'is',
    'Maltese': 'mt',
    'Georgian': 'ka',
    'Armenian': 'hy',
    'Azerbaijani': 'az',
    'Kazakh': 'kk',
    'Kyrgyz': 'ky',
    'Uzbek': 'uz',
    'Tajik': 'tg',
    'Turkmen': 'tk',
    'Mongolian': 'mn',
    'Nepali': 'ne',
    'Sinhala': 'si',
    'Kannada': 'kn',
    'Tamil': 'ta',
    'Telugu': 'te',
    'Malayalam': 'ml',
    'Gujarati': 'gu',
    'Marathi': 'mr',
    'Punjabi': 'pa',
    'Assamese': 'as',
    'Odia': 'or',
    'Kashmiri': 'ks',
    'Sindhi': 'sd',
    'Konkani': 'kok',
    'Manipuri': 'mni',
    'Khasi': 'kha',
    'Mizo': 'lus',
    'Bodo': 'brx',
    'Dogri': 'doi',
    'Sanskrit': 'sa',
    'Kurdish': 'ku',
    'Pashto': 'ps',
    'Dari': 'prs',
    'Kazakh': 'kk',
    'Kyrgyz': 'ky',
    'Uzbek': 'uz',
    'Tajik': 'tg',
    'Turkmen': 'tk',
    'Mongolian': 'mn',
    'Tibetan': 'bo',
    'Uyghur': 'ug',
    'Kazakh': 'kk',
    'Kyrgyz': 'ky',
    'Uzbek': 'uz',
    'Tajik': 'tg',
    'Turkmen': 'tk',
    'Mongolian': 'mn',
    'Tibetan': 'bo',
    'Uyghur': 'ug'
}

@app.route('/')
def index():
    """Main page"""
    return render_template('index.html', languages=LANGUAGES)

@app.route('/translate', methods=['POST'])
def translate():
    """Translate text endpoint"""
    try:
        data = request.get_json()
        text = data.get('text', '').strip()
        source_lang = data.get('source_lang', 'auto')
        target_lang = data.get('target_lang', 'en')
        
        if not text:
            return jsonify({'error': 'No text provided'}), 400
        
        # Use Deep Translator
        translator = GoogleTranslator(source=source_lang, target=target_lang)
        translation = translator.translate(text)
        
        return jsonify({
            'translated_text': translation,
            'source_lang': source_lang,
            'target_lang': target_lang
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/detect_language', methods=['POST'])
def detect_language():
    """Detect language of input text"""
    try:
        data = request.get_json()
        text = data.get('text', '').strip()
        
        if not text:
            return jsonify({'error': 'No text provided'}), 400
        
        translator = GoogleTranslator(source='auto', target='en')
        detected_lang = translator.detect_language(text)
        
        return jsonify({
            'detected_language': detected_lang,
            'confidence': 0.95  
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/get_languages')
def get_languages():
    """Get available languages"""
    return jsonify(LANGUAGES)

if __name__ == '__main__':
    os.makedirs('templates', exist_ok=True)
    
    print("Starting Web Translation Tool...")
    print("Open your browser and go to: http://localhost:5000")
    app.run(debug=True, host='0.0.0.0', port=5000)