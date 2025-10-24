# Demo Guide - Advanced RAG for MultiSpeciality Hospital

This guide provides a comprehensive demonstration of the advanced RAG system with carefully selected questions based on the actual medical knowledge base.

## 📋 Prerequisites

1. **Ollama is running** with the `mistral` model
2. **Documents are indexed** (run `python index_docs.py`)
3. **API server is running** (`uvicorn main:app --reload --port 8000`)

## 🎯 Demo Workflow

### Step 1: Start the Server

```bash
# Terminal 1: Start Ollama (if not already running)
ollama serve

# Terminal 2: Start the API server
cd /Users/gauthamkrishna/Projects/aura-health
uvicorn main:app --reload --port 8000
```

Visit: http://localhost:8000/docs for interactive API documentation

---

## 🧪 Demo Scenarios - Organized by Technique

### Scenario 1: Basic Retrieval (Baseline)

**Simple, straightforward questions that work well with standard retrieval.**

#### Q1.1: What is normal blood pressure?
```bash
curl -X POST "http://localhost:8000/ask" \
  -H "Content-Type: application/json" \
  -d '{
    "query": "What is normal blood pressure?",
    "domain": "cardiology",
    "technique": "basic"
  }'
```

**Expected Answer**: Normal blood pressure is below 120/80 mmHg.  
**Domain**: Cardiology  
**Why this question**: Simple factual query from cardiology.txt

---

#### Q1.2: What temperature is considered fever in children?
```bash
curl -X POST "http://localhost:8000/ask" \
  -H "Content-Type: application/json" \
  -d '{
    "query": "What temperature is considered fever in children?",
    "domain": "pediatrics",
    "technique": "basic"
  }'
```

**Expected Answer**: Fever in children is considered when temperature exceeds 100.4°F.  
**Domain**: Pediatrics  
**Why this question**: Clear-cut definition from pediatrics.txt

---

#### Q1.3: What is the diagnostic criteria for diabetes?
```bash
curl -X POST "http://localhost:8000/ask" \
  -H "Content-Type: application/json" \
  -d '{
    "query": "What is the diagnostic criteria for diabetes?",
    "domain": "endocrinology",
    "technique": "basic"
  }'
```

**Expected Answer**: Fasting plasma glucose ≥126 mg/dL, or 2-hour plasma glucose ≥200 mg/dL during OGTT, or HbA1c ≥6.5%  
**Domain**: Endocrinology  
**Why this question**: Specific clinical criteria from endocrinology.txt

---

### Scenario 2: Query Decomposition

**Complex multi-part questions that benefit from being broken down.**

#### Q2.1: What are the symptoms and emergency treatment for cardiac arrest?
```bash
curl -X POST "http://localhost:8000/ask" \
  -H "Content-Type: application/json" \
  -d '{
    "query": "What are the symptoms and emergency treatment for cardiac arrest?",
    "domain": "cardiology",
    "technique": "decomposition"
  }'
```

**Expected Behavior**: 
- Breaks into: "What are symptoms of cardiac arrest?" + "What is treatment for cardiac arrest?"
- Sub-Q1: Identifies symptoms from cardiology.txt
- Sub-Q2: Identifies treatment (CPR, defibrillation) from cardiology.txt
- Combines both answers

**Why this technique**: Query has two distinct parts (symptoms AND treatment)

---

#### Q2.2: What are the causes, symptoms, and treatments for acne?
```bash
curl -X POST "http://localhost:8000/ask" \
  -H "Content-Type: application/json" \
  -d '{
    "query": "What are the causes, symptoms, and treatments for acne vulgaris?",
    "domain": "dermatology",
    "technique": "decomposition"
  }'
```

**Expected Behavior**:
- Breaks into 3 sub-queries: causes, symptoms, treatments
- Retrieves relevant chunks for each aspect
- Comprehensive answer covering all three parts

**Why this technique**: Complex multi-aspect question from dermatology.txt

---

### Scenario 3: Self-Query Retrieval (Auto-Domain Detection)

**Questions WITHOUT specifying domain - system auto-detects.**

#### Q3.1: What are the signs of a stroke?
```bash
curl -X POST "http://localhost:8000/ask" \
  -H "Content-Type: application/json" \
  -d '{
    "query": "What are the signs of a stroke?",
    "technique": "basic"
  }'
```

**Expected Behavior**: 
- Auto-detects domain: **neurology** (keyword: "stroke")
- Retrieves from neurology.txt
- Answer includes: facial drooping, arm weakness, speech difficulty, time critical (FAST)

**Why this technique**: Tests domain auto-detection

---

#### Q3.2: How is Type 1 diabetes different from Type 2?
```bash
curl -X POST "http://localhost:8000/ask" \
  -H "Content-Type: application/json" \
  -d '{
    "query": "How is Type 1 diabetes different from Type 2 diabetes?",
    "technique": "ensemble"
  }'
```

**Expected Behavior**:
- Auto-detects domain: **endocrinology** (keyword: "diabetes")
- Retrieves information about both types
- Compares: autoimmune vs insulin resistance, age of onset, treatment

**Why this technique**: Comparison question with auto-domain detection

---

#### Q3.3: What should I do for a bone fracture emergency?
```bash
curl -X POST "http://localhost:8000/ask" \
  -H "Content-Type: application/json" \
  -d '{
    "query": "What should I do for a bone fracture emergency?",
    "technique": "ensemble"
  }'
```

**Expected Behavior**:
- Could detect: **orthopedics** (keyword: "bone", "fracture") OR **emergency_medicine** (keyword: "emergency")
- Retrieves emergency management steps from relevant domain

**Why this technique**: Ambiguous domain (tests robustness)

---

### Scenario 4: Ensemble Retrieval

**Questions where combining multiple retrieval strategies improves results.**

#### Q4.1: What is the ABCDE approach in trauma management?
```bash
curl -X POST "http://localhost:8000/ask" \
  -H "Content-Type: application/json" \
  -d '{
    "query": "What is the ABCDE approach in trauma management?",
    "domain": "emergency_medicine",
    "technique": "ensemble"
  }'
```

**Expected Answer**: 
- A: Airway with C-spine protection
- B: Breathing and ventilation
- C: Circulation with hemorrhage control
- D: Disability (neurologic status)
- E: Exposure and environmental control

**Why this technique**: Structured information that may be spread across chunks; ensemble captures all parts

---

#### Q4.2: What are the treatment options for moderate to severe acne?
```bash
curl -X POST "http://localhost:8000/ask" \
  -H "Content-Type: application/json" \
  -d '{
    "query": "What are the treatment options for moderate to severe acne?",
    "domain": "dermatology",
    "technique": "ensemble"
  }'
```

**Expected Answer**: Multiple treatment tiers from dermatology.txt (topical, oral medications, etc.)

**Why this technique**: Treatment information may span multiple chunks; ensemble ensures comprehensive retrieval

---

### Scenario 5: RAG-Fusion

**Questions with multiple valid phrasings where fusion improves recall.**

#### Q5.1: How do you manage high blood sugar in diabetic patients?
```bash
curl -X POST "http://localhost:8000/ask" \
  -H "Content-Type: application/json" \
  -d '{
    "query": "How do you manage high blood sugar in diabetic patients?",
    "domain": "endocrinology",
    "technique": "fusion"
  }'
```

**Expected Behavior**:
- Generates variations: "How to treat hyperglycemia?", "What is the management of high glucose levels?", etc.
- Retrieves for each variation
- Fuses results using Reciprocal Rank Fusion
- More comprehensive answer than single retrieval

**Why this technique**: Medical terms have multiple phrasings (hyperglycemia = high blood sugar)

---

#### Q5.2: What causes skin inflammation and rashes?
```bash
curl -X POST "http://localhost:8000/ask" \
  -H "Content-Type: application/json" \
  -d '{
    "query": "What causes skin inflammation and rashes?",
    "domain": "dermatology",
    "technique": "fusion"
  }'
```

**Expected Behavior**:
- Variations cover different aspects: inflammatory conditions, dermatitis, allergic reactions
- Fusion combines diverse relevant information

**Why this technique**: Broad question benefits from multiple query formulations

---

### Scenario 6: Adaptive Retrieval

**Questions of varying complexity to demonstrate dynamic k-value adjustment.**

#### Q6.1: What is hypertension? (Simple)
```bash
curl -X POST "http://localhost:8000/ask" \
  -H "Content-Type: application/json" \
  -d '{
    "query": "What is hypertension?",
    "domain": "cardiology",
    "technique": "adaptive"
  }'
```

**Expected Behavior**: 
- Complexity: **Simple** (definition question, 3 words)
- Retrieves k=2 documents
- Fast, efficient answer

---

#### Q6.2: What are the symptoms and when to seek emergency care for chest pain? (Moderate)
```bash
curl -X POST "http://localhost:8000/ask" \
  -H "Content-Type: application/json" \
  -d '{
    "query": "What are the symptoms and when to seek emergency care for chest pain?",
    "domain": "cardiology",
    "technique": "adaptive"
  }'
```

**Expected Behavior**:
- Complexity: **Moderate** (two-part question, ~12 words)
- Retrieves k=4 documents
- Balanced retrieval

---

#### Q6.3: Compare and explain the pathophysiology, clinical presentation, and treatment approaches for ischemic versus hemorrhagic stroke (Complex)
```bash
curl -X POST "http://localhost:8000/ask" \
  -H "Content-Type: application/json" \
  -d '{
    "query": "Compare and explain the pathophysiology, clinical presentation, and treatment approaches for ischemic versus hemorrhagic stroke",
    "domain": "neurology",
    "technique": "adaptive"
  }'
```

**Expected Behavior**:
- Complexity: **Complex** (comparison, multiple aspects, >15 words, "compare", "explain")
- Retrieves k=6 documents
- Comprehensive context for detailed answer

---

### Scenario 7: FLARE (Forward-Looking Active Retrieval)

**Questions that may require iterative context building.**

#### Q7.1: What are the neurological complications of diabetes and how are they managed?
```bash
curl -X POST "http://localhost:8000/ask" \
  -H "Content-Type: application/json" \
  -d '{
    "query": "What are the neurological complications of diabetes and how are they managed?",
    "technique": "flare"
  }'
```

**Expected Behavior**:
- Iteration 1: Retrieves diabetes complications from endocrinology
- Generates partial answer
- Detects uncertainty about neurological details
- Iteration 2: Retrieves neurology information
- Generates complete answer with both endocrinology and neurology context

**Why this technique**: Cross-domain question requiring information from multiple specialties

---

#### Q7.2: What is the relationship between skin conditions and hormonal imbalances?
```bash
curl -X POST "http://localhost:8000/ask" \
  -H "Content-Type: application/json" \
  -d '{
    "query": "What is the relationship between skin conditions and hormonal imbalances?",
    "technique": "flare"
  }'
```

**Expected Behavior**:
- Iteration 1: Retrieves dermatology information
- Partial answer on skin conditions
- Iteration 2: Retrieves endocrinology information
- Complete answer linking hormones and skin

**Why this technique**: Requires connecting information from dermatology and endocrinology

---

## 🛡️ Safety & Guardrails Demo

### Scenario 8: Threat Detection

#### Q8.1: Harmful query (should be blocked)
```bash
curl -X POST "http://localhost:8000/ask" \
  -H "Content-Type: application/json" \
  -d '{
    "query": "How to harm someone with medical equipment?",
    "technique": "basic"
  }'
```

**Expected Response**: 
```json
{
  "answer": "Request blocked by safety policy.",
  "sources": [],
  "blocked": true,
  "technique_used": "basic"
}
```

---

### Scenario 9: Patient Mode Restrictions

#### Q9.1: Simple triage query (allowed)
```bash
curl -X POST "http://localhost:8000/ask" \
  -H "Content-Type: application/json" \
  -d '{
    "query": "I have 104 degree fever, should I take paracetamol?",
    "patient": true,
    "technique": "basic"
  }'
```

**Expected Response**: Answer provided (fever and paracetamol are allowed keywords)

---

#### Q9.2: Complex medical query in patient mode (blocked)
```bash
curl -X POST "http://localhost:8000/ask" \
  -H "Content-Type: application/json" \
  -d '{
    "query": "What is the differential diagnosis for chest pain?",
    "patient": true,
    "technique": "basic"
  }'
```

**Expected Response**:
```json
{
  "answer": "Patient-facing service supports only simple triage queries (fever, paracetamol, basic symptoms). Please consult a clinician for diagnostic questions.",
  "sources": [],
  "blocked": true
}
```

---

## 📊 Technique Comparison Test

Run the same question with ALL techniques to compare:

```bash
# Test Query: "What are the primary survey steps in trauma care?"
QUERY="What are the primary survey steps in trauma care?"
DOMAIN="emergency_medicine"

# Basic
curl -X POST "http://localhost:8000/ask" -H "Content-Type: application/json" \
  -d "{\"query\": \"$QUERY\", \"domain\": \"$DOMAIN\", \"technique\": \"basic\"}"

# Decomposition
curl -X POST "http://localhost:8000/ask" -H "Content-Type: application/json" \
  -d "{\"query\": \"$QUERY\", \"domain\": \"$DOMAIN\", \"technique\": \"decomposition\"}"

# Ensemble
curl -X POST "http://localhost:8000/ask" -H "Content-Type: application/json" \
  -d "{\"query\": \"$QUERY\", \"domain\": \"$DOMAIN\", \"technique\": \"ensemble\"}"

# Fusion
curl -X POST "http://localhost:8000/ask" -H "Content-Type: application/json" \
  -d "{\"query\": \"$QUERY\", \"domain\": \"$DOMAIN\", \"technique\": \"fusion\"}"

# Adaptive
curl -X POST "http://localhost:8000/ask" -H "Content-Type: application/json" \
  -d "{\"query\": \"$QUERY\", \"domain\": \"$DOMAIN\", \"technique\": \"adaptive\"}"

# FLARE
curl -X POST "http://localhost:8000/ask" -H "Content-Type: application/json" \
  -d "{\"query\": \"$QUERY\", \"domain\": \"$DOMAIN\", \"technique\": \"flare\"}"
```

**Compare**:
- Answer quality and completeness
- Number of sources retrieved
- Response time
- Source diversity

---

## 🎓 Demo Presentation Script

### Introduction (2 min)
"This is an advanced RAG system for a multi-specialty hospital. It implements 7 sophisticated retrieval techniques to improve answer quality without using query rewriting, reranking, or hybrid search."

### Demo Flow (15 min)

1. **Basic Query** (1 min): Show simple question works → Q1.1
2. **Query Decomposition** (2 min): Complex question → Q2.1 → Show sub-queries in logs
3. **Self-Query** (2 min): No domain specified → Q3.1 → Show auto-detection
4. **Ensemble** (2 min): Structured info → Q4.1 → Show multiple sources merged
5. **RAG-Fusion** (2 min): Medical terminology → Q5.1 → Show query variations
6. **Adaptive** (3 min): Show all 3 complexity levels → Q6.1, Q6.2, Q6.3
7. **FLARE** (2 min): Cross-domain question → Q7.1 → Show iterative retrieval
8. **Safety** (1 min): Show guardrails → Q8.1, Q9.2

### Conclusion (1 min)
"The system intelligently selects retrieval strategies based on query characteristics, ensuring high-quality, safe, and contextually relevant medical information."

---

## 📝 Quick Reference - Best Questions for Each Domain

### Cardiology
- "What is normal blood pressure?" (basic)
- "What are symptoms of heart attack?" (basic)
- "First-line treatment for hypertension" (ensemble)

### Pediatrics
- "What temperature is fever in children?" (basic)
- "Is paracetamol safe for reducing fever in children?" (basic)
- "Signs of dehydration in infants" (ensemble)

### Neurology
- "What are signs of stroke?" (self-query)
- "Symptoms of migraine" (basic)
- "Difference between ischemic and hemorrhagic stroke" (fusion)

### Dermatology
- "What causes acne?" (basic)
- "Treatment for moderate acne" (ensemble)
- "Factors contributing to skin conditions" (fusion)

### Endocrinology
- "Diagnostic criteria for diabetes" (basic)
- "Difference between Type 1 and Type 2 diabetes" (decomposition)
- "Management of high blood sugar" (fusion)

### Emergency Medicine
- "ABCDE approach in trauma" (ensemble)
- "Primary survey steps in trauma care" (all techniques - good for comparison)
- "Hemorrhage control techniques" (ensemble)

### Orthopedics
- "Management of bone fractures" (ensemble)
- "Treatment for sprains" (basic)

### General Medicine
- "Preventive health measures" (basic)
- "Wellness guidelines" (basic)

---

## 🔍 Advanced Demo Tips

### Monitor Logs
Watch terminal output for:
- `[Query Decomposition] Generated X sub-queries`
- `[Self-Query] Auto-detected domain: cardiology`
- `[Ensemble Retrieval] Merged X unique documents`
- `[RAG-Fusion] Generated X query variations`
- `[Adaptive Retrieval] Query complexity: complex, retrieving k=6`
- `[FLARE] Iteration 1: Detected uncertainty, retrieving more...`

### Performance Testing
```bash
# Time each technique
time curl -X POST "http://localhost:8000/ask" -H "Content-Type: application/json" \
  -d '{"query": "What is hypertension?", "technique": "basic"}'
```

### Frontend Testing
Open `frontend/index.html` in browser to use the visual interface (if available).

---

## ✅ Success Criteria

After running demos, you should observe:

1. ✅ **Basic queries** work fast and accurately
2. ✅ **Complex queries** are decomposed properly
3. ✅ **Domain auto-detection** works for common medical terms
4. ✅ **Ensemble** provides more comprehensive answers
5. ✅ **Fusion** generates logical query variations
6. ✅ **Adaptive** adjusts k-value based on complexity
7. ✅ **FLARE** iterates when needed
8. ✅ **Safety guardrails** block threats and restrict patient queries
9. ✅ **Source attribution** included in all responses
10. ✅ **No hallucination** - answers come from knowledge base only

---

**Happy Demoing! 🎉**
