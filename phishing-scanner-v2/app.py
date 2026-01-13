import os
import sys
from flask import Flask, render_template, request, jsonify

# Ensure utils can be imported even when running from Render
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from utils.url_analyzer import analyze_url
from utils.helpers import normalize_url

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze():
    raw_url = request.form.get('url', '').strip()

    if not raw_url:
        return jsonify({"error": "Please enter a URL"}), 400

    url = normalize_url(raw_url)

    try:
        result = analyze_url(url)
        return jsonify(result)
    except Exception as e:
        return jsonify({"error": f"Analysis failed: {str(e)}"}), 500

if __name__ == "__main__":
    port = int(os.environ.get('PORT', 5000))
    app.run(debug=False, host='0.0.0.0', port=port)
