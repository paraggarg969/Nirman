import re
import math
from collections import Counter
from typing import Dict, List, Tuple
import nltk
from nltk.sentiment import SentimentIntensityAnalyzer
from nltk.tokenize import word_tokenize, sent_tokenize
from nltk.corpus import stopwords
import language_tool_python

# Download required NLTK data
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt', quiet=True)

try:
    nltk.data.find('vader_lexicon')
except LookupError:
    nltk.download('vader_lexicon', quiet=True)

try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords', quiet=True)

class ScoringEngine:
    """
    Main scoring engine that combines rule-based, NLP-based, and data-driven approaches
    """
    
    def __init__(self):
        # Initialize LanguageTool with graceful fallback to public API
        try:
            self.grammar_tool = language_tool_python.LanguageTool('en-US')
            self.grammar_mode = 'local'
        except Exception as exc:
            # When the offline bundle fails to download (e.g., due to ZIP issues),
            # attempt to fall back gracefully. Some environments block the hosted API,
            # so if that also fails we proceed with grammar scoring disabled.
            print(f"[Grammar] Local LanguageTool unavailable: {exc}")
            try:
                self.grammar_tool = language_tool_python.LanguageToolPublicAPI('en-US')
                self.grammar_mode = 'public'
            except Exception as api_exc:
                print(f"[Grammar] Public API unavailable: {api_exc}. Grammar scoring will be approximated.")
                self.grammar_tool = None
                self.grammar_mode = 'disabled'
        self.sentiment_analyzer = SentimentIntensityAnalyzer()
        self.stop_words = set(stopwords.words('english'))
        
        # Define rubric structure based on the case study
        self.rubric = {
            'content_structure': {
                'salutation': {'weight': 5, 'keywords': ['hello', 'hi', 'good morning', 'good afternoon', 'good evening', 'greetings', 'excited', 'feeling great']},
                'keyword_presence': {'weight': 30, 'must_have': ['name', 'age', 'school', 'class', 'family'], 'good_to_have': ['origin', 'location', 'ambition', 'goal', 'dream', 'fun fact', 'interesting', 'strength', 'achievement']},
                'flow': {'weight': 5}
            },
            'speech_rate': {
                'wpm': {'weight': 10}
            },
            'language_grammar': {
                'grammar_errors': {'weight': 10},
                'vocabulary_richness': {'weight': 10}
            },
            'clarity': {
                'filler_words': {'weight': 15}
            },
            'engagement': {
                'sentiment': {'weight': 15}
            }
        }
        
        # Filler words list
        self.filler_words = ['um', 'uh', 'er', 'ah', 'like', 'you know', 'well', 'so', 'actually', 'basically', 'literally', 'right', 'okay', 'ok']
    
    def calculate_scores(self, transcript: str) -> Dict:
        """
        Main method to calculate all scores
        Returns a dictionary with overall score and per-criterion details
        """
        # Basic statistics
        word_count = len(word_tokenize(transcript.lower()))
        sentence_count = len(sent_tokenize(transcript))
        
        # Calculate scores for each criterion
        criteria_scores = []
        total_score = 0
        
        # 1. Content & Structure (40 points)
        salutation_score, salutation_feedback = self._score_salutation(transcript)
        keyword_score, keyword_feedback = self._score_keyword_presence(transcript)
        flow_score, flow_feedback = self._score_flow(transcript)
        
        content_structure_score = salutation_score + keyword_score + flow_score
        criteria_scores.append({
            'criterion': 'Content & Structure',
            'score': content_structure_score,
            'max_score': 40,
            'details': {
                'salutation': {'score': salutation_score, 'max_score': 5, 'feedback': salutation_feedback},
                'keyword_presence': {'score': keyword_score, 'max_score': 30, 'feedback': keyword_feedback},
                'flow': {'score': flow_score, 'max_score': 5, 'feedback': flow_feedback}
            }
        })
        total_score += content_structure_score
        
        # 2. Speech Rate (10 points)
        wpm_score, wpm_feedback = self._score_speech_rate(transcript, word_count)
        criteria_scores.append({
            'criterion': 'Speech Rate',
            'score': wpm_score,
            'max_score': 10,
            'details': {
                'wpm': {'score': wpm_score, 'max_score': 10, 'feedback': wpm_feedback}
            }
        })
        total_score += wpm_score
        
        # 3. Language & Grammar (20 points)
        grammar_score, grammar_feedback = self._score_grammar(transcript, word_count)
        vocab_score, vocab_feedback = self._score_vocabulary_richness(transcript, word_count)
        
        language_grammar_score = grammar_score + vocab_score
        criteria_scores.append({
            'criterion': 'Language & Grammar',
            'score': language_grammar_score,
            'max_score': 20,
            'details': {
                'grammar': {'score': grammar_score, 'max_score': 10, 'feedback': grammar_feedback},
                'vocabulary': {'score': vocab_score, 'max_score': 10, 'feedback': vocab_feedback}
            }
        })
        total_score += language_grammar_score
        
        # 4. Clarity (15 points)
        filler_score, filler_feedback = self._score_filler_words(transcript, word_count)
        criteria_scores.append({
            'criterion': 'Clarity',
            'score': filler_score,
            'max_score': 15,
            'details': {
                'filler_words': {'score': filler_score, 'max_score': 15, 'feedback': filler_feedback}
            }
        })
        total_score += filler_score
        
        # 5. Engagement (15 points)
        sentiment_score, sentiment_feedback = self._score_sentiment(transcript)
        criteria_scores.append({
            'criterion': 'Engagement',
            'score': sentiment_score,
            'max_score': 15,
            'details': {
                'sentiment': {'score': sentiment_score, 'max_score': 15, 'feedback': sentiment_feedback}
            }
        })
        total_score += sentiment_score
        
        return {
            'overall_score': round(total_score, 2),
            'word_count': word_count,
            'sentence_count': sentence_count,
            'criteria': criteria_scores
        }
    
    def _score_salutation(self, transcript: str) -> Tuple[float, str]:
        """
        Score salutation level (0-5 points)
        """
        transcript_lower = transcript.lower()
        
        # Check for excellent salutations
        excellent_phrases = ['excited to introduce', 'feeling great', 'pleased to introduce', 'delighted to introduce']
        if any(phrase in transcript_lower for phrase in excellent_phrases):
            return 5.0, "Excellent salutation with engaging phrases"
        
        # Check for basic salutations
        basic_salutations = ['hello', 'hi', 'good morning', 'good afternoon', 'good evening', 'greetings']
        if any(sal in transcript_lower for sal in basic_salutations):
            return 4.0, "Good salutation present"
        
        # No salutation
        return 0.0, "No salutation found. Consider starting with a greeting."
    
    def _score_keyword_presence(self, transcript: str) -> Tuple[float, str]:
        """
        Score keyword presence (0-30 points)
        Must have: 20 points, Good to have: 10 points
        """
        transcript_lower = transcript.lower()
        found_must_have = []
        found_good_to_have = []
        
        # Check must-have keywords
        must_have_patterns = {
            'name': r'\b(?:my name is|i am|myself|i\'m|call me)\s+[A-Z][a-z]+',
            'age': r'\b(?:i am|i\'m|aged|years old)\s+\d+',
            'school': r'\b(?:school|institute|academy|college)\b',
            'class': r'\b(?:class|grade|standard)\s+\d+',
            'family': r'\b(?:family|mother|father|parents|siblings|brother|sister|parents)\b'
        }
        
        for keyword, pattern in must_have_patterns.items():
            if re.search(pattern, transcript_lower, re.IGNORECASE):
                found_must_have.append(keyword)
        
        # Check good-to-have keywords
        good_to_have_patterns = {
            'origin': r'\b(?:from|origin|born|hometown|native)\b',
            'location': r'\b(?:live in|located|reside|city|town|village)\b',
            'ambition': r'\b(?:ambition|goal|dream|aspire|want to be|wish to)\b',
            'fun fact': r'\b(?:fun fact|interesting|special|unique)\b',
            'strength': r'\b(?:strength|good at|excel|talented|skill)\b',
            'achievement': r'\b(?:achievement|award|won|accomplished|success)\b'
        }
        
        for keyword, pattern in good_to_have_patterns.items():
            if re.search(pattern, transcript_lower, re.IGNORECASE):
                found_good_to_have.append(keyword)
        
        # Calculate scores
        must_have_score = (len(found_must_have) / len(must_have_patterns)) * 20
        good_to_have_score = min(len(found_good_to_have) / len(good_to_have_patterns), 1.0) * 10
        
        total_score = must_have_score + good_to_have_score
        
        feedback = f"Must-have keywords found: {', '.join(found_must_have) if found_must_have else 'None'}. "
        feedback += f"Good-to-have keywords found: {', '.join(found_good_to_have) if found_good_to_have else 'None'}."
        
        return round(total_score, 2), feedback
    
    def _score_flow(self, transcript: str) -> Tuple[float, str]:
        """
        Score flow/structure (0-5 points)
        Checks if introduction follows: Salutation -> Basic details -> Additional Details -> Closing
        """
        transcript_lower = transcript.lower()
        
        # Check for salutation at start
        has_salutation_start = any(sal in transcript_lower[:100] for sal in ['hello', 'hi', 'good morning', 'good afternoon'])
        
        # Check for closing at end
        has_closing = any(close in transcript_lower[-100:] for close in ['thank you', 'thanks', 'thank you for listening'])
        
        # Check for basic details (name, age, school) in first half
        first_half = transcript_lower[:len(transcript_lower)//2]
        has_basic_details = bool(re.search(r'\b(?:name|age|school|class)\b', first_half))
        
        # Check for additional details (hobbies, interests) in second half
        second_half = transcript_lower[len(transcript_lower)//2:]
        has_additional_details = bool(re.search(r'\b(?:hobby|interest|enjoy|like|favorite|fun fact)\b', second_half))
        
        if has_salutation_start and has_basic_details and has_additional_details and has_closing:
            return 5.0, "Excellent flow: Salutation -> Basic details -> Additional details -> Closing"
        elif has_salutation_start and has_basic_details:
            return 3.0, "Good flow, but could improve structure with additional details and closing"
        else:
            return 0.0, "Flow could be improved. Follow: Salutation -> Basic details -> Additional details -> Closing"
    
    def _score_speech_rate(self, transcript: str, word_count: int) -> Tuple[float, str]:
        """
        Score speech rate/WPM (0-10 points)
        Assumes average speaking duration of 52 seconds for 131 words (from sample)
        For this calculation, we'll estimate based on typical speaking rate
        Ideal: 111-140 WPM (10 points)
        Good: 141-160 WPM or 100-110 WPM (8 points)
        Acceptable: 80-99 WPM or 161-180 WPM (5 points)
        Too fast/slow: >180 WPM or <80 WPM (2 points)
        """
        # Estimate duration based on typical speaking patterns
        # Average speaking rate is about 150 words per minute
        # We'll use a heuristic: if transcript is well-structured, assume normal pace
        # For scoring, we'll estimate WPM based on content structure
        
        # Heuristic: Well-structured transcripts with proper punctuation suggest normal pace
        sentences = sent_tokenize(transcript)
        avg_words_per_sentence = word_count / len(sentences) if sentences else 0
        
        # Estimate WPM (this is a simplified approach)
        # NOTE: In production, WPM would be calculated from actual audio duration.
        # For the case study, we use a heuristic based on sentence structure.
        # Well-structured sentences (5-20 words) typically indicate normal speaking pace
        if 5 <= avg_words_per_sentence <= 20:  # Well-structured sentences
            wpm_estimate = 125  # Ideal range (111-140)
        elif 3 <= avg_words_per_sentence < 5 or 20 < avg_words_per_sentence <= 25:
            wpm_estimate = 150  # Good range (141-160)
        elif avg_words_per_sentence < 3:
            wpm_estimate = 200  # Too fast (>180)
        elif avg_words_per_sentence > 25:
            wpm_estimate = 70   # Too slow (<80)
        else:
            wpm_estimate = 105  # Borderline (100-110)
        
        # Score based on WPM ranges
        if 111 <= wpm_estimate <= 140:
            score = 10.0
            feedback = f"Excellent speech rate (estimated {wpm_estimate} WPM). Ideal pace for clear communication."
        elif (100 <= wpm_estimate < 111) or (141 <= wpm_estimate <= 160):
            score = 8.0
            feedback = f"Good speech rate (estimated {wpm_estimate} WPM). Slightly adjust for optimal clarity."
        elif (80 <= wpm_estimate < 100) or (161 <= wpm_estimate <= 180):
            score = 5.0
            feedback = f"Acceptable speech rate (estimated {wpm_estimate} WPM). Try to maintain 111-140 WPM for best results."
        else:
            score = 2.0
            feedback = f"Speech rate needs improvement (estimated {wpm_estimate} WPM). Aim for 111-140 WPM."
        
        return score, feedback
    
    def _score_grammar(self, transcript: str, word_count: int) -> Tuple[float, str]:
        """
        Score grammar using LanguageTool (0-10 points)
        Grammar Score = 1 - min(errors per 100 words / 10, 1)
        """
        if not self.grammar_tool:
            # Grammar engine unavailable; return neutral score with guidance.
            return 5.0, "Grammar checker unavailable. Please review sentence structure manually."
        
        try:
            errors = self.grammar_tool.check(transcript)
            error_count = len(errors)
            
            errors_per_100_words = (error_count / word_count) * 100 if word_count > 0 else 0
            grammar_score = 1 - min(errors_per_100_words / 10, 1)
            
            # Scale to 0-10
            score = grammar_score * 10
            
            if score >= 9:
                feedback = f"Excellent grammar. Found {error_count} error(s)."
            elif score >= 7:
                feedback = f"Good grammar with minor issues. Found {error_count} error(s)."
            elif score >= 5:
                feedback = f"Grammar needs improvement. Found {error_count} error(s). Review sentence structure."
            else:
                feedback = f"Grammar requires significant improvement. Found {error_count} error(s)."
            
            return round(score, 2), feedback
            
        except Exception as e:
            # Fallback if LanguageTool fails mid-check
            return 5.0, f"Grammar check unavailable: {str(e)}"
    
    def _score_vocabulary_richness(self, transcript: str, word_count: int) -> Tuple[float, str]:
        """
        Score vocabulary richness using TTR (Type-Token Ratio) (0-10 points)
        TTR = Distinct words / Total words
        """
        if word_count == 0:
            return 0.0, "No words found"
        
        tokens = word_tokenize(transcript.lower())
        # Remove punctuation and get unique words
        words = [w for w in tokens if w.isalpha()]
        distinct_words = len(set(words))
        total_words = len(words)
        
        if total_words == 0:
            return 0.0, "No valid words found"
        
        ttr = distinct_words / total_words
        
        # Score based on TTR ranges
        if ttr >= 0.9:
            score = 10.0
        elif ttr >= 0.7:
            score = 8.0
        elif ttr >= 0.5:
            score = 6.0
        elif ttr >= 0.3:
            score = 4.0
        else:
            score = 2.0
        
        feedback = f"Vocabulary richness (TTR): {ttr:.2f}. Used {distinct_words} unique words out of {total_words} total words."
        
        return round(score, 2), feedback
    
    def _score_filler_words(self, transcript: str, word_count: int) -> Tuple[float, str]:
        """
        Score filler word usage (0-15 points)
        Filler Word Rate = (Number of filler words / Total words) * 100
        """
        if word_count == 0:
            return 0.0, "No words found"
        
        tokens = word_tokenize(transcript.lower())
        filler_count = sum(1 for token in tokens if token in self.filler_words)
        
        filler_rate = (filler_count / word_count) * 100
        
        # Score based on filler rate
        if filler_rate <= 3:
            score = 15.0
        elif filler_rate <= 6:
            score = 12.0
        elif filler_rate <= 9:
            score = 9.0
        elif filler_rate <= 12:
            score = 6.0
        else:
            score = 3.0
        
        feedback = f"Filler word rate: {filler_rate:.2f}% ({filler_count} filler words found). "
        if filler_count > 0:
            feedback += "Try to reduce filler words for clearer communication."
        else:
            feedback += "Excellent! No filler words detected."
        
        return round(score, 2), feedback
    
    def _score_sentiment(self, transcript: str) -> Tuple[float, str]:
        """
        Score sentiment/positivity using VADER (0-15 points)
        Uses compound score from VADER sentiment analyzer
        """
        scores = self.sentiment_analyzer.polarity_scores(transcript)
        compound_score = scores['compound']  # Range: -1 to 1
        
        # Normalize to 0-1 range (positivity probability)
        positivity = (compound_score + 1) / 2
        
        # Score based on positivity ranges
        if positivity >= 0.9:
            score = 15.0
        elif positivity >= 0.7:
            score = 12.0
        elif positivity >= 0.5:
            score = 9.0
        elif positivity >= 0.3:
            score = 6.0
        else:
            score = 3.0
        
        feedback = f"Sentiment score: {positivity:.2f} (positive). "
        feedback += f"Breakdown: Positive={scores['pos']:.2f}, Neutral={scores['neu']:.2f}, Negative={scores['neg']:.2f}"
        
        return round(score, 2), feedback

