# Online Text Translator 🌍

A modern, web-based language translation tool built with **Flask** and **Deep Translator**. Instantly translate text between 60+ languages with a beautiful, responsive interface.

## Features

- 🌐 Translate text between 60+ languages
- 🕵️ Auto language detection
- 📋 Copy translation to clipboard
- 🔊 Text-to-speech for translated text
- 💻 Clean, mobile-friendly UI
- ⚡ Fast and easy to use

## Demo

![Screenshot](translator.png) 

## Tech Stack

- **Backend:** Python, Flask, Deep Translator
- **Frontend:** HTML, CSS, JavaScript

## Getting Started

### Prerequisites

- Python 3.7+
- pip

### Installation

1. **Clone the repository:**
    ```sh
    git clone https://github.com/yourusername/online_text_translator.git
    cd online_text_translator
    ```

2. **Install dependencies:**
    ```sh
    pip install -r requirements.txt
    ```
    Or manually:
    ```sh
    pip install flask deep-translator requests
    ```

3. **Run the app:**
    ```sh
    python web_translator.py
    ```

4. **Open your browser and go to:**
    ```
    http://localhost:5000
    ```

## Usage

- Enter your text, select source and target languages, and click **Translate**.
- Use **Auto Detect** to automatically detect the source language.
- Use the **Copy**, **Speak**, and **Detect Language** buttons for extra features.
- Swap languages and text with the swap button.

## Project Structure

```
online_text_translator/
│
├── web_translator.py         # Flask backend
├── requirements.txt          # Python dependencies
└── templates/
    └── index.html            # Frontend UI
```

## Dependencies

- [Flask](https://flask.palletsprojects.com/)
- [deep-translator](https://github.com/nidhaloff/deep-translator)
- requests

*Made by Priyanshu*