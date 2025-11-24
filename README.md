# Nirmaan AI - Communication Skills Analyzer

An AI-powered tool to analyze and score students' spoken communication skills based on self-introduction transcripts. The tool combines rule-based methods, NLP-based semantic scoring, and data-driven rubric weighting to provide comprehensive feedback.

## Features

- **Multi-Approach Scoring**: Combines rule-based, NLP-based, and data-driven methods
- **Comprehensive Analysis**: Evaluates 5 main criteria with detailed sub-metrics
- **Real-time Feedback**: Provides detailed per-criterion feedback and suggestions
- **User-Friendly Interface**: Clean, modern web UI for easy interaction
- **File Upload Support**: Upload text files or paste transcript directly

## Scoring Criteria

The tool evaluates transcripts across 5 main criteria (total 100 points):

1. **Content & Structure (40 points)**
   - Salutation Level (5 points)
   - Keyword Presence (30 points)
   - Flow & Structure (5 points)

2. **Speech Rate (10 points)**
   - Words Per Minute (WPM) analysis

3. **Language & Grammar (20 points)**
   - Grammar errors detection (10 points)
   - Vocabulary richness/TTR (10 points)

4. **Clarity (15 points)**
   - Filler word rate analysis

5. **Engagement (15 points)**
   - Sentiment/positivity analysis using VADER

## Installation

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Step 1: Clone the Repository

```bash
git clone <repository-url>
cd "Nirmaan code"
```

### Step 2: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 3: Run the Application

```bash
python app.py
```

The application will start on `http://localhost:5000`

## Usage

1. **Open the Application**: Navigate to `http://localhost:5000` in your web browser

2. **Enter Transcript**: 
   - Paste your transcript text directly into the text area, OR
   - Click "Upload Text File" to upload a `.txt` file, OR
   - Click "Paste Sample Text" to use the provided sample

3. **Score Transcript**: Click the "Score Transcript" button

4. **View Results**: 
   - Overall score (0-100)
   - Word and sentence count
   - Detailed per-criterion scores with feedback

## Scoring Formula

### Overall Score Calculation

The overall score is the sum of all criterion scores, normalized to 0-100:

```
Overall Score = Σ(Criterion Scores)
```

### Individual Criterion Scoring

1. **Salutation Level**: Pattern matching for greeting phrases (0-5 points)
2. **Keyword Presence**: Regex-based detection of must-have and good-to-have keywords (0-30 points)
3. **Flow**: Structure analysis checking order: Salutation → Basic Details → Additional Details → Closing (0-5 points)
4. **Speech Rate**: Estimated WPM based on sentence structure (0-10 points)
5. **Grammar**: LanguageTool-based error detection with formula: `1 - min(errors_per_100_words / 10, 1)` (0-10 points)
6. **Vocabulary Richness**: Type-Token Ratio (TTR) = Distinct words / Total words (0-10 points)
7. **Filler Words**: Percentage calculation: `(filler_words / total_words) * 100` (0-15 points)
8. **Sentiment**: VADER sentiment analyzer compound score normalized to 0-1 (0-15 points)

## API Endpoints

### POST `/api/score`

Score a transcript text.

**Request Body:**
```json
{
  "transcript": "Your transcript text here..."
}
```

**Response:**
```json
{
  "overall_score": 86.0,
  "word_count": 131,
  "sentence_count": 11,
  "criteria": [
    {
      "criterion": "Content & Structure",
      "score": 29.0,
      "max_score": 40,
      "details": {
        "salutation": {
          "score": 4.0,
          "max_score": 5,
          "feedback": "Good salutation present"
        },
        ...
      }
    },
    ...
  ]
}
```

### GET `/api/health`

Health check endpoint.

**Response:**
```json
{
  "status": "healthy"
}
```

## Project Structure

```
.
├── app.py                 # Flask application and API routes
├── scoring_engine.py      # Core scoring logic and algorithms
├── requirements.txt       # Python dependencies
├── README.md             # This file
├── DEPLOYMENT.md         # Deployment instructions
└── static/
    ├── index.html        # Frontend HTML
    ├── style.css         # Frontend styles
    └── script.js         # Frontend JavaScript
```

## Technologies Used

- **Backend**: Python, Flask
- **NLP**: NLTK, LanguageTool, VADER Sentiment Analyzer
- **Frontend**: HTML5, CSS3, JavaScript (Vanilla)
- **Deployment**: Flask development server (can be deployed to any WSGI server)

## Limitations & Notes

- Speech rate (WPM) is estimated based on sentence structure since audio duration is not available
- Grammar checking requires internet connection for LanguageTool (first run may download data)
- NLTK data will be automatically downloaded on first run
- For production deployment, consider using a proper WSGI server like Gunicorn

## Troubleshooting

### NLTK Data Download Issues
If you encounter NLTK data download errors, manually download:
```python
import nltk
nltk.download('punkt')
nltk.download('vader_lexicon')
nltk.download('stopwords')
```

### LanguageTool Issues
- If the local LanguageTool bundle fails to download (e.g., corrupted ZIP), the app automatically tries the public API.  
- If both local and public modes are unavailable, the grammar check is disabled gracefully and a neutral score (5/10) is applied with a warning message.  
- To force a fresh download, delete `C:\Users\<you>\.cache\language_tool*` (or the equivalent path on Linux/Mac) and rerun the app.

### Port Already in Use
If port 5000 is already in use, modify the port in `app.py`:
```python
app.run(host='0.0.0.0', port=5001, debug=True)
```

## Future Enhancements

- Audio file upload and transcription integration
- More sophisticated NLP models for semantic similarity
- Export results to PDF/Excel
- Historical score tracking
- Comparison with previous attempts

## License

This project is developed for Nirmaan AI Communication Program case study.

## Contact

For questions or issues, please refer to the repository or contact the development team.


