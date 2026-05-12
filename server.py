from flask import Flask, render_template, jsonify, send_from_directory
import json
import os

app = Flask(__name__, static_folder='.', template_folder='.')

PROSPECTS_FILE = 'prospects.json'

@app.route('/')
def index():
    return send_from_directory('.', 'internal_agency.html')

@app.route('/internal_agency')
def internal_agency():
    return send_from_directory('.', 'internal_agency.html')

@app.route('/api/prospects')
def get_prospects():
    if not os.path.exists(PROSPECTS_FILE):
        return jsonify([])
    with open(PROSPECTS_FILE, 'r', encoding='utf-8') as f:
        return jsonify(json.load(f))

@app.route('/<path:path>')
def serve_static(path):
    return send_from_directory('.', path)

if __name__ == '__main__':
    print("🚀 Internal Agency Server starting at http://localhost:5001")
    app.run(debug=True, port=5001)
