const API_URL = window.location.origin;

// Sample text for quick testing
const SAMPLE_TEXT = `Hello everyone, myself Muskan, studying in class 8th B section from Christ Public School. 

I am 13 years old. I live with my family. There are 3 people in my family, me, my mother and my father.

One special thing about my family is that they are very kind hearted to everyone and soft spoken. One thing I really enjoy is play, playing cricket and taking wickets.

A fun fact about me is that I see in mirror and talk by myself. One thing people don't know about me is that I once stole a toy from one of my cousin.

My favorite subject is science because it is very interesting. Through science I can explore the whole world and make the discoveries and improve the lives of others. 

Thank you for listening.`;

// DOM elements
const transcriptInput = document.getElementById('transcriptInput');
const scoreBtn = document.getElementById('scoreBtn');
const clearBtn = document.getElementById('clearBtn');
const pasteBtn = document.getElementById('pasteBtn');
const fileInput = document.getElementById('fileInput');
const loadingSection = document.getElementById('loadingSection');
const resultsSection = document.getElementById('resultsSection');
const errorSection = document.getElementById('errorSection');
const errorMessage = document.getElementById('errorMessage');

// Event listeners
scoreBtn.addEventListener('click', handleScore);
clearBtn.addEventListener('click', handleClear);
pasteBtn.addEventListener('click', handlePasteSample);
fileInput.addEventListener('change', handleFileUpload);

// Handle scoring
async function handleScore() {
    const transcript = transcriptInput.value.trim();
    
    if (!transcript) {
        showError('Please enter a transcript to analyze.');
        return;
    }
    
    // Show loading, hide results and errors
    loadingSection.style.display = 'block';
    resultsSection.style.display = 'none';
    errorSection.style.display = 'none';
    scoreBtn.disabled = true;
    
    try {
        const response = await fetch(`${API_URL}/api/score`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ transcript }),
        });
        
        const data = await response.json();
        
        if (!response.ok) {
            throw new Error(data.error || 'Failed to score transcript');
        }
        
        displayResults(data);
        
    } catch (error) {
        showError(error.message || 'An error occurred while scoring the transcript.');
    } finally {
        loadingSection.style.display = 'none';
        scoreBtn.disabled = false;
    }
}

// Display results
function displayResults(data) {
    // Overall score
    document.getElementById('overallScore').textContent = Math.round(data.overall_score);
    document.getElementById('wordCount').textContent = data.word_count;
    document.getElementById('sentenceCount').textContent = data.sentence_count;
    
    // Criteria scores
    const criteriaList = document.getElementById('criteriaList');
    criteriaList.innerHTML = '';
    
    data.criteria.forEach(criterion => {
        const criterionCard = createCriterionCard(criterion);
        criteriaList.appendChild(criterionCard);
    });
    
    // Show results, hide errors
    resultsSection.style.display = 'block';
    errorSection.style.display = 'none';
    
    // Scroll to results
    resultsSection.scrollIntoView({ behavior: 'smooth', block: 'start' });
}

// Create criterion card
function createCriterionCard(criterion) {
    const card = document.createElement('div');
    card.className = 'criterion-card';
    
    const percentage = (criterion.score / criterion.max_score) * 100;
    
    card.innerHTML = `
        <div class="criterion-header">
            <span class="criterion-name">${criterion.criterion}</span>
            <span class="criterion-score">${criterion.score.toFixed(2)} / ${criterion.max_score}</span>
        </div>
        <div class="progress-bar">
            <div class="progress-fill" style="width: ${percentage}%"></div>
        </div>
        <div class="criterion-details">
            ${Object.entries(criterion.details).map(([key, detail]) => `
                <div class="detail-item">
                    <div class="detail-header">
                        <span class="detail-name">${formatDetailName(key)}</span>
                        <span class="detail-score">${detail.score.toFixed(2)} / ${detail.max_score}</span>
                    </div>
                    <div class="detail-feedback">${detail.feedback}</div>
                </div>
            `).join('')}
        </div>
    `;
    
    return card;
}

// Format detail name for display
function formatDetailName(key) {
    const names = {
        'salutation': 'Salutation Level',
        'keyword_presence': 'Keyword Presence',
        'flow': 'Flow & Structure',
        'wpm': 'Speech Rate (WPM)',
        'grammar': 'Grammar',
        'vocabulary': 'Vocabulary Richness',
        'filler_words': 'Filler Words',
        'sentiment': 'Sentiment & Positivity'
    };
    return names[key] || key.replace(/_/g, ' ').replace(/\b\w/g, l => l.toUpperCase());
}

// Handle clear
function handleClear() {
    transcriptInput.value = '';
    resultsSection.style.display = 'none';
    errorSection.style.display = 'none';
    transcriptInput.focus();
}

// Handle paste sample
function handlePasteSample() {
    transcriptInput.value = SAMPLE_TEXT;
    transcriptInput.focus();
}

// Handle file upload
function handleFileUpload(event) {
    const file = event.target.files[0];
    if (!file) return;
    
    const reader = new FileReader();
    reader.onload = (e) => {
        transcriptInput.value = e.target.result;
    };
    reader.readAsText(file);
}

// Show error
function showError(message) {
    errorMessage.textContent = message;
    errorSection.style.display = 'block';
    resultsSection.style.display = 'none';
    errorSection.scrollIntoView({ behavior: 'smooth', block: 'start' });
}

// Allow Enter key to submit (Ctrl+Enter)
transcriptInput.addEventListener('keydown', (e) => {
    if (e.ctrlKey && e.key === 'Enter') {
        handleScore();
    }
});


