# MediGuide Health Assistant

MediGuide is a Streamlit health-information chatbot that matches a question to a local symptom reference dataset and offers simple wellness tips. It can translate replies into several languages.

> **Health notice:** This project is for general education only. It does not diagnose conditions or replace professional medical advice. Contact a qualified healthcare professional about health concerns.

## What it can do

- Match a question against the included health reference dataset.
- Offer a wellness tip based on words in your question.
- Translate replies into English, Hindi, Gujarati, Korean, Turkish, German, French, Arabic, Urdu, Tamil, Telugu, Chinese, or Japanese.
- Keep the dataset in the project folder; no separate database setup is needed.

## Screenshots

### Welcome screen
![MediGuide welcome screen](images/Main_Screen.png)

### Choose a language
![Language menu](images/Dropdown_languages.png)

### Health guidance in English
![English health guidance](images/Suggestion_english.png)

### Health guidance in Gujarati
![Gujarati health guidance](images/Suggestion_gujarati.png)

### Wellness tip in English
![English wellness tip](images/tip_english.png)

### Wellness tip in Korean
![Korean wellness tip](images/tip_korean.png)

## Setup (simple steps)

You need Python 3.9 or newer and an internet connection for installing packages, downloading the language model the first time, and translating non-English replies.

1. **Get the project.** Download and unzip it, or clone the repository:
   ```bash
   git clone https://github.com/adibshaikh0313/AI-Health-Assistant.git
   cd AI-Health-Assistant
   ```
   If you downloaded a ZIP, open a terminal in the unzipped project folder instead.

2. **Create a virtual environment:**
   - macOS or Linux: `python3 -m venv .venv`
   - Windows: `py -m venv .venv`

3. **Activate it:**
   - macOS or Linux: `source .venv/bin/activate`
   - Windows: `.venv\Scripts\activate`

4. **Install the packages:**
   ```bash
   python -m pip install -r requirement.txt
   ```

5. **Start MediGuide:**
   ```bash
   streamlit run chat.py
   ```

6. **Open the local address** shown in the terminal (usually `http://localhost:8501`) in your browser. The first launch downloads the sentence-embedding model and may take a little longer.

Keep `dataset - Sheet1.csv` in the same folder as `chat.py`.

## Project files

- `chat.py` — Streamlit chatbot and interface
- `dataset - Sheet1.csv` — local health reference data
- `requirement.txt` — Python packages to install
- `images/` — README screenshots

## Author

**Aradhya Pundir**

## License

MIT License

Copyright (c) 2026 Aradhya Pundir

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
