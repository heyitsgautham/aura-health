// Application State
let currentRole = 'landing';
let currentDomain = 'all';
let currentTechnique = 'ensemble';

// Technique descriptions
const techniqueDescriptions = {
    'ensemble': 'Combines multiple retrieval strategies for best results (recommended)',
    'basic': 'Standard semantic search - fastest option',
    'decomposition': 'Breaks complex queries into simpler sub-questions',
    'fusion': 'Generates query variations and fuses results using RRF',
    'adaptive': 'Auto-adjusts retrieval based on query complexity',
    'flare': 'Iterative retrieval with uncertainty detection - most thorough'
};

// API Configuration
const API_BASE_URL = 'http://localhost:8000';

// Page Navigation
function selectRole(role) {
    // Hide all pages
    document.querySelectorAll('.page').forEach(page => {
        page.classList.remove('active');
    });

    // Show selected page
    currentRole = role;
    if (role === 'landing') {
        document.getElementById('landing-page').classList.add('active');
    } else if (role === 'doctor') {
        document.getElementById('doctor-page').classList.add('active');
    } else if (role === 'patient') {
        document.getElementById('patient-page').classList.add('active');
    }
}

// Domain Selection (Doctor Dashboard)
function selectDomain(domain) {
    currentDomain = domain;

    // Update active button
    document.querySelectorAll('.domain-btn').forEach(btn => {
        btn.classList.remove('active');
    });
    document.querySelector(`[data-domain="${domain}"]`).classList.add('active');

    // Update display
    const displayText = domain === 'all' ? 'All Specialties' :
        domain.charAt(0).toUpperCase() + domain.slice(1).replace('_', ' ');
    document.querySelector('.domain-badge').textContent = displayText;
}

// Technique Selection
function selectTechnique(technique) {
    currentTechnique = technique;

    // Update active button
    document.querySelectorAll('.technique-btn').forEach(btn => {
        btn.classList.remove('active');
    });
    document.querySelector(`[data-technique="${technique}"]`).classList.add('active');

    // Update display
    const displayText = technique.charAt(0).toUpperCase() + technique.slice(1);
    document.getElementById('technique-badge').textContent = displayText;

    // Update description
    const description = document.getElementById('technique-description');
    if (description) {
        description.textContent = techniqueDescriptions[technique];
    }
}

// Load Demo Query
function loadDemoQuery(query) {
    document.getElementById('doctor-query').value = query;
    document.getElementById('doctor-query').focus();
}

// Clear Query
function clearQuery() {
    const input = currentRole === 'doctor' ?
        document.getElementById('doctor-query') :
        document.getElementById('patient-query');
    input.value = '';
}

// Submit Doctor Query
async function submitDoctorQuery() {
    const queryInput = document.getElementById('doctor-query');
    const resultsContainer = document.getElementById('doctor-results');
    const query = queryInput.value.trim();

    if (!query) {
        alert('Please enter a query');
        return;
    }

    // Show loading
    resultsContainer.innerHTML = `
        <div class="loading">
            <div class="spinner"></div>
            <p style="margin-top: 1rem; color: var(--text-secondary);">
                Using <strong>${currentTechnique.toUpperCase()}</strong> technique to search knowledge base...
            </p>
        </div>
    `;
    resultsContainer.classList.add('show');

    try {
        const requestBody = {
            query: query,
            patient: false,
            technique: currentTechnique
        };

        // Add domain if specific specialty selected
        if (currentDomain !== 'all') {
            requestBody.domain = currentDomain;
        }

        const response = await fetch(`${API_BASE_URL}/ask`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify(requestBody)
        });

        const data = await response.json();

        if (response.ok) {
            displayDoctorResults(data, resultsContainer);
        } else {
            throw new Error(data.detail || 'An error occurred');
        }
    } catch (error) {
        resultsContainer.innerHTML = `
            <div class="error-message">
                <strong>Error:</strong> ${error.message}
                <br><br>
                <small>Please ensure the API server is running on ${API_BASE_URL}</small>
            </div>
        `;
    }
}

// Display Doctor Results
function displayDoctorResults(data, container) {
    let sourcesHtml = '';
    let statsHtml = '';

    // Display technique stats if available
    if (data.technique_used) {
        const techniqueEmoji = {
            'ensemble': '⚡',
            'basic': '🎯',
            'decomposition': '🔄',
            'fusion': '🔀',
            'adaptive': '🎚️',
            'flare': '🔥'
        };

        statsHtml = `
            <div class="result-stats">
                <div class="stat-item">
                    <span class="stat-icon">${techniqueEmoji[data.technique_used] || '🔍'}</span>
                    <span class="stat-label">Technique:</span>
                    <span class="stat-value">${data.technique_used.toUpperCase()}</span>
                </div>
                ${data.num_sources_retrieved ? `
                    <div class="stat-item">
                        <span class="stat-icon">📚</span>
                        <span class="stat-label">Sources:</span>
                        <span class="stat-value">${data.num_sources_retrieved}</span>
                    </div>
                ` : ''}
            </div>
        `;
    }

    if (data.sources && data.sources.length > 0) {
        sourcesHtml = `
            <div class="result-sources">
                <h4>📚 Sources from Knowledge Base</h4>
                ${data.sources.map((source, index) => {
            const metadata = source.metadata || {};
            const domainName = metadata.domain || 'General';
            const sourceName = metadata.source || 'Medical Literature';
            const chunkInfo = metadata.chunk_id ? ` (Chunk ${metadata.chunk_id})` : '';

            return `
                        <div class="source-item">
                            <span class="source-number">${index + 1}.</span>
                            <span class="source-badge">${domainName}</span>
                            <span class="source-text">${sourceName}${chunkInfo}</span>
                        </div>
                    `;
        }).join('')}
            </div>
        `;
    }

    container.innerHTML = `
        <div class="result-card">
            <div class="result-header">
                <div class="result-icon">💡</div>
                <div class="result-title">Medical Knowledge Response</div>
            </div>
            ${statsHtml}
            <div class="result-answer">
                ${formatAnswer(data.answer)}
            </div>
            ${sourcesHtml}
            <div class="result-footer">
                <small>⚠️ This information is for educational purposes. Always consult healthcare professionals for medical decisions.</small>
            </div>
        </div>
    `;
}

// Submit Patient Query
async function submitPatientQuery() {
    const queryInput = document.getElementById('patient-query');
    const resultsContainer = document.getElementById('patient-results');
    const query = queryInput.value.trim();

    if (!query) {
        alert('Please enter a question');
        return;
    }

    // Show loading
    resultsContainer.innerHTML = `
        <div class="loading">
            <div class="spinner"></div>
            <p style="margin-top: 1rem; color: var(--text-secondary);">Getting your answer...</p>
        </div>
    `;
    resultsContainer.classList.add('show');

    try {
        const response = await fetch(`${API_BASE_URL}/ask`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                query: query,
                patient: true
            })
        });

        const data = await response.json();

        if (response.ok) {
            displayPatientResults(data, resultsContainer);
        } else {
            throw new Error(data.detail || 'An error occurred');
        }
    } catch (error) {
        resultsContainer.innerHTML = `
            <div class="error-message">
                <strong>Unable to get answer:</strong> ${error.message}
                <br><br>
                <small>If this is an emergency, please call 911 or visit the nearest hospital.</small>
            </div>
        `;
    }
}

// Display Patient Results
function displayPatientResults(data, container) {
    const isRestricted = data.answer.includes('This portal is designed for basic health questions');
    const icon = isRestricted ? '⚠️' : '✅';

    container.innerHTML = `
        <div class="result-card">
            <div class="result-header">
                <div class="result-icon" style="background: linear-gradient(135deg, #34D399 0%, var(--patient-color) 100%);">${icon}</div>
                <div class="result-title">Health Information</div>
            </div>
            <div class="result-answer">
                ${formatAnswer(data.answer)}
            </div>
            ${!isRestricted ? `
                <div style="margin-top: 1rem; padding: 1rem; background: #FEF3C7; border-radius: 8px; font-size: 0.9rem;">
                    <strong>⚠️ Important:</strong> This information is for general guidance only. 
                    For personalized medical advice, please consult with a healthcare professional.
                </div>
            ` : ''}
        </div>
    `;
}

// Ask Predefined Patient Question
function askPatientQuestion(question) {
    document.getElementById('patient-query').value = question;
    submitPatientQuery();
}

// Format Answer Text
function formatAnswer(text) {
    // Convert newlines to paragraphs
    const paragraphs = text.split('\n').filter(p => p.trim());
    return paragraphs.map(p => `<p style="margin-bottom: 0.75rem;">${escapeHtml(p)}</p>`).join('');
}

// Escape HTML
function escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}

// Enter key handling
document.addEventListener('DOMContentLoaded', () => {
    // Doctor query input
    const doctorInput = document.getElementById('doctor-query');
    if (doctorInput) {
        doctorInput.addEventListener('keydown', (e) => {
            if (e.key === 'Enter' && e.ctrlKey) {
                submitDoctorQuery();
            }
        });
    }

    // Patient query input
    const patientInput = document.getElementById('patient-query');
    if (patientInput) {
        patientInput.addEventListener('keydown', (e) => {
            if (e.key === 'Enter' && e.ctrlKey) {
                submitPatientQuery();
            }
        });
    }
});

// Sample Data for Demo (if API is not available)
function loadDemoData() {
    console.log('Demo mode: API not available, using sample data');
}
