from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import os
from scoring_engine import ScoringEngine

app = Flask(__name__, static_folder='static', static_url_path='')
CORS(app)

# Initialize scoring engine
scoring_engine = ScoringEngine()

@app.route('/')
def index():
    """Serve the main HTML page"""
    return send_from_directory('static', 'index.html')

@app.route('/api/score', methods=['POST'])
def score_transcript():
    """
    Main API endpoint to score a transcript
    Expected input: {'transcript': 'text string'}
    """
    try:
        data = request.get_json()
        
        if not data or 'transcript' not in data:
            return jsonify({'error': 'Transcript text is required'}), 400
        
        transcript = data['transcript'].strip()
        
        if not transcript:
            return jsonify({'error': 'Transcript cannot be empty'}), 400
        
        # Calculate scores
        result = scoring_engine.calculate_scores(transcript)
        
        return jsonify(result), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({'status': 'healthy'}), 200

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=True)


