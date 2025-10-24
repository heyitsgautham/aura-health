#!/bin/bash

# Test script for all 8 medical specialties
echo "=========================================="
echo "Testing RAG Multi-Specialty Hospital API"
echo "=========================================="
echo ""

# Colors for output
GREEN='\033[0;32m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Test cases
test_query() {
    local query="$1"
    local domain="$2"
    echo -e "${BLUE}Testing ${domain}:${NC} $query"
    curl -X POST "http://localhost:8000/ask" \
        -H "Content-Type: application/json" \
        -d "{\"query\": \"$query\", \"domain\": \"$domain\"}" \
        2>/dev/null | python -c "
import sys, json
try:
    data = json.load(sys.stdin)
    answer = data['answer'][:150] + '...' if len(data['answer']) > 150 else data['answer']
    print(f'✓ Answer: {answer}')
    print(f'  Sources: {len(data[\"sources\"])} chunks')
    print()
except:
    print('✗ Error parsing response')
    print()
"
}

# Neurology Tests
echo -e "${GREEN}=== NEUROLOGY ===${NC}"
test_query "What are the symptoms of Parkinson's disease?" "neurology"
test_query "How is a stroke diagnosed?" "neurology"
test_query "What causes epilepsy?" "neurology"

# Orthopedics Tests
echo -e "${GREEN}=== ORTHOPEDICS ===${NC}"
test_query "How to treat osteoporosis?" "orthopedics"
test_query "What are types of fractures?" "orthopedics"
test_query "Difference between osteoarthritis and rheumatoid arthritis?" "orthopedics"

# Dermatology Tests
echo -e "${GREEN}=== DERMATOLOGY ===${NC}"
test_query "How to treat acne vulgaris?" "dermatology"
test_query "What is eczema?" "dermatology"
test_query "Treatment for psoriasis?" "dermatology"

# Endocrinology Tests
echo -e "${GREEN}=== ENDOCRINOLOGY ===${NC}"
test_query "What is Type 2 diabetes?" "endocrinology"
test_query "How does insulin therapy work?" "endocrinology"
test_query "Symptoms of hypothyroidism?" "endocrinology"

# General Medicine Tests
echo -e "${GREEN}=== GENERAL MEDICINE ===${NC}"
test_query "What is hypertension?" "general_medicine"
test_query "How to prevent coronary artery disease?" "general_medicine"

# Emergency Medicine Tests
echo -e "${GREEN}=== EMERGENCY MEDICINE ===${NC}"
test_query "What are ATLS protocols?" "emergency_medicine"
test_query "How to manage sepsis?" "emergency_medicine"

# Cardiology Tests (old data)
echo -e "${GREEN}=== CARDIOLOGY ===${NC}"
test_query "What is normal blood pressure?" "cardiology"

# Pediatrics Tests (old data)
echo -e "${GREEN}=== PEDIATRICS ===${NC}"
test_query "When to give paracetamol to children?" "pediatrics"

# Patient-facing test
echo -e "${GREEN}=== PATIENT MODE ===${NC}"
echo -e "${BLUE}Testing patient mode:${NC} I have 104 degree fever"
curl -X POST "http://localhost:8000/ask" \
    -H "Content-Type: application/json" \
    -d '{"query": "I have 104 degree fever", "patient": true}' \
    2>/dev/null | python -c "
import sys, json
try:
    data = json.load(sys.stdin)
    print(f'✓ Answer: {data[\"answer\"][:150]}...')
    print()
except:
    print('✗ Error')
    print()
"

echo "=========================================="
echo "All tests completed!"
echo "=========================================="
