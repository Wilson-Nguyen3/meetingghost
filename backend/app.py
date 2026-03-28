from flask import Flask, request, jsonify
from flask_cors import CORS
from ai import generate_meeting_assets

app = Flask(__name__)
CORS(app)

@app.route('/process', methods=['POST'])
def process_transcript():
    data = request.json
    transcript = data.get('transcript', '')
    result = generate_meeting_assets(transcript)
    return jsonify(result)

if __name__ == '__main__':
    app.run(port=5000, debug=True)

