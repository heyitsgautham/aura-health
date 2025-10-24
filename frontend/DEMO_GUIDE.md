# Frontend Demo Guide - Advanced RAG Techniques

## 🎯 Quick Start

### 1. Start the API Server
```bash
cd /Users/gauthamkrishna/Projects/aura-health
uvicorn main:app --reload --port 8000
```

### 2. Open Frontend
Open `frontend/index.html` in your browser or use:
```bash
open frontend/index.html
# Or
python3 -m http.server 8080 --directory frontend
# Then visit: http://localhost:8080
```

---

## 🖥️ Frontend Features

### Landing Page
- **Role Selection**: Choose between Medical Professional or Patient Portal
- Clean, professional design

### Medical Professional Dashboard

#### Left Sidebar:
1. **Medical Specialties** - Select domain:
   - 🏥 All Specialties
   - 🧠 Neurology
   - 🦴 Orthopedics
   - 🩺 Dermatology
   - 💉 Endocrinology
   - ❤️ Cardiology
   - 👶 Pediatrics
   - 🏨 General Medicine
   - 🚑 Emergency Medicine

2. **🚀 RAG Technique Selector** (NEW!):
   - ⚡ **Ensemble** (Recommended) - Best quality/speed
   - 🎯 **Basic** - Fastest
   - 🔄 **Decomposition** - Multi-part questions
   - 🔀 **RAG-Fusion** - Synonym handling
   - 🎚️ **Adaptive** - Auto-adjust
   - 🔥 **FLARE** - Iterative (most thorough)

#### Main Content:
- **Query Header**: Shows selected specialty and technique
- **Demo Query Buttons**: Quick-load example queries
- **Query Input**: Enter your medical question
- **Results Display**: 
  - Technique used
  - Number of sources
  - Answer with proper formatting
  - Source attribution with metadata

---

## 🎬 Demo Workflow

### Scenario 1: Compare Techniques with Same Query

1. **Select Specialty**: Cardiology
2. **Load Demo Query**: Click "Blood Pressure"
3. **Try Each Technique**:
   - Click **Basic** → Submit → Observe speed and results
   - Click **Ensemble** → Submit → Compare quality
   - Click **FLARE** → Submit → Notice thoroughness

### Scenario 2: Domain Auto-Detection

1. **Select Specialty**: All Specialties (no filter)
2. **Enter Query**: "What are the signs of a stroke?"
3. **Use Technique**: Ensemble
4. **Observe**: System auto-detects Neurology domain
5. **Check Sources**: All from neurology.txt

### Scenario 3: Complex Multi-Part Question

1. **Select Technique**: Decomposition
2. **Load Demo Query**: "Diabetes Info" 
   - Full query: "What are the symptoms and treatment for diabetes?"
3. **Submit**
4. **Observe**: Query broken into sub-questions (check API logs)
5. **Result**: Comprehensive answer covering both aspects

### Scenario 4: Medical Synonyms

1. **Select Technique**: RAG-Fusion
2. **Enter Query**: "How to manage high blood sugar in diabetic patients?"
3. **Submit**
4. **Observe**: System generates variations (hyperglycemia, elevated glucose)
5. **Result**: Better coverage through query variations

### Scenario 5: Cross-Domain Question

1. **Select Technique**: FLARE
2. **Enter Query**: "What are the neurological complications of diabetes?"
3. **Submit**
4. **Observe**: Takes longer (iterative retrieval)
5. **Result**: Information from both Endocrinology AND Neurology

---

## 🎨 UI Elements Explained

### Technique Badges
- **Blue badge** in header shows currently selected technique
- **Hover** over technique buttons to see tooltips
- **Yellow box** below technique selector shows description

### Result Stats
After query submission, see:
- 🔍 **Technique Used**: Confirms which technique ran
- 📚 **Sources Retrieved**: Number of documents used

### Source Attribution
Each result shows:
- **Source number**
- **Domain badge** (colored)
- **File name** and chunk ID

---

## 📱 Responsive Design

Frontend works on:
- ✅ Desktop (optimal)
- ✅ Tablet
- ✅ Mobile (vertical layout)

---

## 🎯 Demo Queries by Technique

### For Basic (Fast Testing)
- "What is normal blood pressure?"
- "What temperature is considered fever?"
- "What is hypertension?"

### For Decomposition (Multi-Part)
- "What are the symptoms and treatment for cardiac arrest?"
- "What are the causes, symptoms, and treatments for acne?"

### For Ensemble (General Purpose)
- "What is the ABCDE approach in trauma management?"
- Click demo button: "Trauma Protocol"

### For RAG-Fusion (Synonyms)
- "How to manage high blood sugar in diabetic patients?"
- "What causes skin inflammation and rashes?"

### For Adaptive (Variable Complexity)
Simple: "What is diabetes?"
Moderate: "What are symptoms and treatment for stroke?"
Complex: "Compare Type 1 and Type 2 diabetes pathophysiology"

### For FLARE (Cross-Domain)
- "What are neurological complications of diabetes?"
- "What is the relationship between skin conditions and hormones?"

---

## 🎤 Live Demo Presentation

### Opening (1 min)
1. Open landing page
2. "This is Aura Health - an advanced RAG system for medical knowledge"
3. Show role selection

### Medical Professional Dashboard (8 min)

**Part 1: Basic Functionality (2 min)**
1. Select role → Doctor
2. Show specialty selector
3. Show technique selector → "Notice 6 different techniques"
4. Load demo query: "Blood Pressure"
5. Submit with Basic technique
6. Show result format

**Part 2: Technique Comparison (3 min)**
1. Keep same query
2. Switch to Ensemble → Submit
3. Compare: "More sources, better quality"
4. Switch to FLARE → Submit
5. Point out: "Takes longer but most thorough"

**Part 3: Advanced Features (3 min)**
1. Select Decomposition
2. Load "Diabetes Info" demo query
3. Submit and explain: "System breaks complex question into parts"
4. Show sources from different chunks
5. Point out technique badge and stats

### Patient Portal (2 min)
1. Switch role → Patient
2. Show simplified interface
3. Try allowed query: "104 degree fever with paracetamol"
4. Show safety restrictions work

### Closing (1 min)
1. Return to doctor dashboard
2. Recap: "7 techniques, domain-specific, safe, sourced"
3. "All running locally with Ollama"

---

## 🔧 Troubleshooting

### No Results / Error
1. **Check API**: Is `uvicorn main:app --reload --port 8000` running?
2. **Check Ollama**: Is Ollama running? `ollama list`
3. **Check Console**: Open browser DevTools (F12) → Console tab
4. **Check Network**: DevTools → Network tab → Look for failed requests

### CORS Errors
- API should have CORS middleware enabled in `main.py`
- Restart API server if needed

### Slow Response
- FLARE technique is intentionally slower (iterative)
- Fusion also takes more time (query variations)
- Basic is fastest for testing

---

## 🎨 Customization Tips

### Change Color Scheme
Edit `styles.css`:
```css
:root {
    --primary-color: #4F46E5;  /* Change this */
}
```

### Add More Demo Queries
Edit `index.html`:
```html
<button class="demo-query-btn" onclick="loadDemoQuery('Your query here')">
    Button Text
</button>
```

### Change Default Technique
Edit `script.js`:
```javascript
let currentTechnique = 'ensemble';  // Change to: basic, fusion, etc.
```

---

## ✅ Pre-Demo Checklist

- [ ] API server running (`uvicorn main:app --reload --port 8000`)
- [ ] Ollama running with mistral model
- [ ] Documents indexed (`python index_docs.py`)
- [ ] Frontend opened in browser
- [ ] Tested at least one query in each mode
- [ ] Browser console clear of errors

---

## 🎯 Key Points to Highlight

1. **7 Advanced Techniques** - Not just basic RAG
2. **Visual Technique Selection** - Easy to compare
3. **Source Attribution** - Transparency
4. **Domain-Specific** - 8 medical specialties
5. **Safety Features** - Patient mode restrictions
6. **Real-time Stats** - See technique used and sources
7. **Professional UI** - Clean, intuitive design

---

**Ready to Demo! 🚀**
