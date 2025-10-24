# 🎯 Quick Demo Reference Card

## 🚀 Start Demo (Choose One)

### Option 1: One Command
```bash
./start_demo.sh
```

### Option 2: Manual
```bash
# Terminal 1
uvicorn main:app --reload --port 8000

# Terminal 2  
open frontend/index.html
```

---

## 🎬 3-Minute Demo Flow

### 1️⃣ Landing (15 sec)
- Open frontend → Shows role selection
- Click **"Medical Professional"**

### 2️⃣ Interface Tour (30 sec)
Point out:
- **Left**: 8 medical specialties
- **Left**: 6 RAG techniques (⚡ Ensemble is default)
- **Top**: Demo query buttons
- **Main**: Query input area

### 3️⃣ Basic Demo (45 sec)
- Click demo: **"Blood Pressure"**
- Click **"Search Knowledge Base"**
- Show result: Answer + Stats + Sources

### 4️⃣ Technique Comparison (60 sec)
- Switch to **🎯 Basic** → Submit → "Fast but simple"
- Switch to **🔥 FLARE** → Submit → "Slower but thorough"
- Compare results side-by-side

### 5️⃣ Complex Question (30 sec)
- Select **🔄 Decomposition**
- Click demo: **"Diabetes Info"**
- Submit → Show comprehensive answer

---

## 🎨 Visual Highlights

### What to Point Out
✅ **Technique badges** - Blue badge shows current technique  
✅ **Stats display** - Technique used + source count  
✅ **Domain badges** - Color-coded specialties  
✅ **Source attribution** - File name + chunk ID  
✅ **Loading messages** - Shows technique being used  

---

## 📝 Talking Points

### Opening
"This is an advanced RAG system with 7 different retrieval techniques you can switch between in real-time."

### During Demo
"Notice the technique badge here - we're using Ensemble, which combines multiple strategies."

"Watch the loading message - it tells you which technique is running."

"The results show which technique was used and how many sources were retrieved."

"All sources are attributed with domain and file information."

### Closing
"All 7 techniques run locally with Ollama. The system is domain-aware, provides full source attribution, and includes safety guardrails."

---

## 🔢 Technique Quick Reference

| Emoji | Name | Speed | Best For |
|-------|------|-------|----------|
| ⚡ | Ensemble | Fast | **Default/Production** |
| 🎯 | Basic | Fastest | Simple queries |
| 🔄 | Decomposition | Medium | Multi-part questions |
| 🔀 | RAG-Fusion | Slow | Medical synonyms |
| 🎚️ | Adaptive | Variable | Auto-adjusting |
| 🔥 | FLARE | Slowest | Cross-domain |

---

## 🎯 Demo Queries by Goal

### Show Speed
Query: "What is normal blood pressure?"
- Basic: ~0.5s
- Ensemble: ~1s
- FLARE: ~3s

### Show Quality
Query: "What is the ABCDE approach in trauma?"
- Use: **Ensemble** (comprehensive)

### Show Decomposition
Query: Click **"Diabetes Info"**
- Multi-part question → Sub-queries

### Show Auto-Detection
Query: "What are signs of a stroke?"
- Domain: None (All Specialties)
- System auto-detects → Neurology

---

## 💡 If Asked...

**Q: What makes this advanced?**
A: "7 different retrieval strategies beyond basic semantic search - decomposition, fusion, iterative retrieval, adaptive complexity handling."

**Q: Why multiple techniques?**
A: "Different queries need different approaches. Simple questions don't need complex retrieval, but multi-part questions benefit from decomposition."

**Q: How does domain detection work?**
A: "Keyword mapping. Words like 'heart', 'cardiac' → Cardiology. 'Diabetes', 'insulin' → Endocrinology."

**Q: Is this better than ChatGPT?**
A: "Different purpose. This runs locally, cites specific sources from your knowledge base, and is domain-specific. No hallucinations - only answers from your documents."

---

## 🐛 Emergency Fixes

### No results showing
```bash
# Check API is running
curl http://localhost:8000/ask

# Restart API
pkill -f uvicorn
uvicorn main:app --reload --port 8000
```

### Frontend error in console
- Press F12 → Console
- Most likely: API not running or wrong URL
- Fix: Ensure API on port 8000

### Slow FLARE technique
- This is normal! It's iterative
- Say: "FLARE does multiple retrieval rounds for thoroughness"

---

## ✅ Pre-Demo Checklist

- [ ] Ollama running: `ollama list` shows mistral
- [ ] API running: Browser shows http://localhost:8000/docs
- [ ] Frontend open in browser
- [ ] Tested one query successfully
- [ ] Browser console clear (F12)
- [ ] Know your opening line
- [ ] Have 2-3 queries ready

---

## 🎤 Opening Lines (Pick One)

**Option 1 (Technical):**
"I've built an advanced RAG system with 7 different retrieval techniques - from basic semantic search to iterative FLARE with uncertainty detection."

**Option 2 (Problem-Solution):**
"Traditional RAG systems use one-size-fits-all retrieval. This system lets you choose from 7 techniques optimized for different query types."

**Option 3 (Demo-First):**
"Let me show you something cool - this medical knowledge system lets you switch between different AI retrieval techniques in real-time and compare results."

---

## 🎬 Closing Lines (Pick One)

**Option 1:**
"All running locally with Ollama, fully sourced from our knowledge base, and ready for production use in medical settings."

**Option 2:**
"The system combines advanced RAG techniques, domain-specific knowledge, safety guardrails, and full source transparency."

**Option 3:**
"What you've seen is 7 advanced RAG techniques, 8 medical domains, complete source attribution, and a professional interface - all deployable locally."

---

## 📱 Quick Contacts

- **Documentation**: See README.md
- **Demo Scenarios**: See DEMO.md (40+ test cases)
- **Frontend Guide**: See frontend/DEMO_GUIDE.md
- **Technical Details**: See ADVANCED_RAG_GUIDE.md

---

**You're Ready! Break a leg! 🎭**
