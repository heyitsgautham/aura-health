# Aura Health Frontend

Modern, responsive frontend for the RAG Multi-Specialty Hospital AI Assistant.

## Features

### 🏥 Medical Professional Dashboard
- **Domain-Specific Search**: Filter by medical specialty (Cardiology, Pediatrics, Neurology, etc.)
- **Comprehensive Knowledge Access**: Full access to medical knowledge base
- **Source Attribution**: View sources for each answer with domain tags
- **Clean Interface**: Professional design optimized for medical workflows

### 👤 Patient Portal
- **Quick Questions**: Pre-defined common health questions for easy access
- **Simple Interface**: User-friendly design for patients
- **Limited Scope**: Restricted to basic health guidance (fever, symptoms, medication timing)
- **Safety Disclaimers**: Clear emergency guidance and limitations

### 🎨 Design Features
- **Modern UI**: Clean, professional design with smooth animations
- **Responsive**: Works on desktop, tablet, and mobile devices
- **Accessible**: High contrast, readable fonts, clear navigation
- **Role-Based**: Separate interfaces optimized for doctors vs patients

## Getting Started

### Prerequisites
- Backend API running on `http://localhost:8000`
- Modern web browser (Chrome, Firefox, Safari, Edge)

### Running the Frontend

#### Option 1: Direct File Opening
Simply open `index.html` in your web browser:
```bash
open frontend/index.html  # macOS
# or
xdg-open frontend/index.html  # Linux
# or double-click index.html in Windows Explorer
```

#### Option 2: Local Web Server (Recommended)
Using Python:
```bash
cd frontend
python3 -m http.server 8080
```

Then open http://localhost:8080 in your browser.

Using Node.js:
```bash
cd frontend
npx http-server -p 8080
```

#### Option 3: VS Code Live Server
1. Install "Live Server" extension in VS Code
2. Right-click on `index.html`
3. Select "Open with Live Server"

## Usage

### For Medical Professionals

1. **Select Role**: Click "Medical Professional" on landing page
2. **Choose Specialty**: Select from sidebar (or "All Specialties" for broad search)
3. **Enter Query**: Type medical question in search box
4. **Review Results**: View answer with source attribution
5. **Switch Domains**: Change specialty as needed for different queries

**Example Queries:**
- "What are the symptoms of myocardial infarction?"
- "Recommended vaccination schedule for infants"
- "Treatment protocol for acute stroke"

### For Patients

1. **Select Role**: Click "Patient Portal" on landing page
2. **Quick Questions**: Click pre-defined questions for instant answers
3. **Custom Query**: Type your own basic health question
4. **Review Answer**: Get simple, clear health guidance

**Allowed Query Types:**
- Fever and temperature guidance
- Basic symptom information
- Medication timing (paracetamol, etc.)
- When to seek medical care

**Restricted Queries:**
- Complex diagnoses
- Specific treatment plans
- Prescription recommendations

## Design System

### Color Palette

**Primary (Medical Professional)**
- Primary: `#4F46E5` (Indigo)
- Primary Dark: `#4338CA`
- Primary Light: `#818CF8`

**Secondary (Patient Portal)**
- Patient Green: `#10B981`
- Patient Dark: `#059669`

**Semantic Colors**
- Success: `#10B981`
- Warning: `#F59E0B`
- Danger: `#EF4444`

**Neutrals**
- Background: `#F9FAFB`
- Surface: `#FFFFFF`
- Text Primary: `#111827`
- Text Secondary: `#6B7280`
- Border: `#E5E7EB`

### Typography
- Font Family: Inter (Google Fonts)
- Weights: 300, 400, 500, 600, 700
- Base Size: 16px
- Line Height: 1.6

### Components

#### Buttons
- **Primary**: Solid fill, for main actions
- **Secondary**: Outlined, for alternative actions
- **Text**: Transparent, for tertiary actions

#### Cards
- Border radius: 12px
- Shadow: Subtle elevation
- Padding: 1.5-2rem
- Border: 1px solid border-color

#### Input Fields
- Border radius: 8px
- Focus state: Blue ring (doctor) / Green ring (patient)
- Placeholder text: Secondary color

## API Integration

### Endpoints Used

**POST /ask**
```javascript
{
  "query": "medical question",
  "domain": "cardiology",  // optional, for doctors
  "patient": false          // true for patient portal
}
```

**Response**
```javascript
{
  "answer": "Response text...",
  "sources": [
    {
      "domain": "cardiology",
      "source": "cardiology.txt"
    }
  ]
}
```

### Error Handling
- Connection errors: Shows friendly message to check API
- Query restrictions: Displays guardrail messages for patients
- Threatening queries: Blocked with safety policy message

## Customization

### Adding New Specialties

1. Update `index.html` sidebar:
```html
<button class="domain-btn" data-domain="neurology" onclick="selectDomain('neurology')">
    <span class="domain-icon">🧠</span> Neurology
</button>
```

2. Update specialty tags on landing page

### Changing Colors

Edit CSS variables in `styles.css`:
```css
:root {
    --primary-color: #4F46E5;  /* Change primary color */
    --patient-color: #10B981;  /* Change patient color */
}
```

### Adding Quick Questions

Update patient portal section in `index.html`:
```html
<button class="question-card" onclick="askPatientQuestion('Your question here')">
    <span class="q-icon">🤒</span>
    <span class="q-text">Question label</span>
</button>
```

## File Structure

```
frontend/
├── index.html          # Main HTML structure
├── styles.css          # All styling and design system
├── script.js           # Application logic and API calls
└── README.md          # This file
```

## Browser Compatibility

- ✅ Chrome 90+
- ✅ Firefox 88+
- ✅ Safari 14+
- ✅ Edge 90+

## Accessibility

- Semantic HTML elements
- ARIA labels where needed
- Keyboard navigation support
- High contrast ratios (WCAG AA compliant)
- Focus indicators
- Screen reader friendly

## Performance

- Minimal dependencies (no frameworks)
- Optimized CSS
- Lazy loading for results
- Efficient DOM manipulation

## Security Considerations

- Input sanitization (HTML escaping)
- CORS handling for API calls
- No sensitive data in localStorage
- Secure HTTPS recommended for production

## Future Enhancements

- [ ] Dark mode toggle
- [ ] Multi-language support
- [ ] Voice input for queries
- [ ] Export results as PDF
- [ ] Bookmarking favorite queries
- [ ] Advanced search filters
- [ ] Real-time query suggestions
- [ ] Integration with EHR systems

## Support

For issues or questions:
1. Check backend API is running
2. Check browser console for errors
3. Verify API endpoint URL in `script.js`
4. Review browser compatibility

## License

Part of Aura Health RAG Multi-Specialty Hospital project.
