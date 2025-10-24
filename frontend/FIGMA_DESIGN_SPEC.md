# Figma Design System Specification
## Aura Health - RAG Multi-Specialty Hospital

---

## 🎨 Design Overview

This document provides specifications for creating the Aura Health interface in Figma or any design tool.

### Design Philosophy
- **Clean & Professional**: Medical-grade interface with trust and clarity
- **Role-Based Design**: Distinct visual identity for doctors vs patients
- **Accessible**: WCAG AA compliant with high contrast ratios
- **Modern**: Contemporary UI with smooth interactions

---

## 📐 Layout & Grid System

### Desktop Layout
- **Container Max Width**: 1200px
- **Content Width**: 900px (doctor queries)
- **Sidebar Width**: 280px
- **Gutter**: 32px
- **Grid Columns**: 12

### Mobile Breakpoints
- Mobile: < 768px
- Tablet: 768px - 1024px
- Desktop: > 1024px

### Spacing Scale
```
4px   - xs
8px   - sm
12px  - md
16px  - base
24px  - lg
32px  - xl
48px  - 2xl
64px  - 3xl
```

---

## 🎨 Color System

### Primary Palette (Medical Professional)
```
Primary:       #4F46E5 (Indigo 600)
Primary Dark:  #4338CA (Indigo 700)
Primary Light: #818CF8 (Indigo 400)
Primary BG:    #EEF2FF (Indigo 50)
```

### Secondary Palette (Patient Portal)
```
Patient Green:      #10B981 (Emerald 500)
Patient Dark:       #059669 (Emerald 600)
Patient Light:      #34D399 (Emerald 400)
Patient BG:         #D1FAE5 (Emerald 100)
```

### Semantic Colors
```
Success:  #10B981 (Emerald 500)
Warning:  #F59E0B (Amber 500)
Danger:   #EF4444 (Red 500)
Info:     #3B82F6 (Blue 500)
```

### Neutral Palette
```
Background:     #F9FAFB (Gray 50)
Surface:        #FFFFFF (White)
Border:         #E5E7EB (Gray 200)
Text Primary:   #111827 (Gray 900)
Text Secondary: #6B7280 (Gray 500)
Text Disabled:  #D1D5DB (Gray 300)
```

### Warning Backgrounds
```
Warning BG:  #FEF3C7 (Amber 100)
Warning Text: #92400E (Amber 900)
Error BG:    #FEE2E2 (Red 100)
Error Text:  #991B1B (Red 900)
```

---

## 📝 Typography

### Font Family
**Primary**: Inter (Google Fonts)
**Fallback**: -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif

### Font Weights
```
Light:       300
Regular:     400
Medium:      500
Semibold:    600
Bold:        700
```

### Type Scale

**Headings**
```
H1: 40px / 2.5rem - Bold (Landing page title)
H2: 32px / 2rem - Bold (Page titles)
H3: 24px / 1.5rem - Semibold (Section headers)
H4: 20px / 1.25rem - Semibold (Card titles)
H5: 18px / 1.125rem - Medium (Subsections)
```

**Body Text**
```
Large:   18px / 1.125rem - Regular (Lead text)
Base:    16px / 1rem - Regular (Body text)
Small:   14px / 0.875rem - Regular (Meta info)
XSmall:  12px / 0.75rem - Regular (Labels)
```

### Line Heights
```
Tight:   1.25 (Headings)
Normal:  1.5  (UI text)
Relaxed: 1.6  (Body text)
Loose:   1.8  (Reading text)
```

### Letter Spacing
```
Tight:   -0.02em (Large headings)
Normal:  0 (Default)
Wide:    0.05em (Uppercase labels)
```

---

## 🧩 Component Specifications

### Buttons

#### Primary Button
```
Height: 44px
Padding: 12px 24px
Border Radius: 8px
Font: 16px Medium
Background: #4F46E5
Color: White
Hover: #4338CA
Shadow: 0 1px 2px rgba(0,0,0,0.05)
```

#### Secondary Button
```
Height: 44px
Padding: 12px 24px
Border: 1px solid #E5E7EB
Border Radius: 8px
Font: 16px Medium
Background: White
Color: #111827
Hover Background: #F9FAFB
```

#### Patient Button
```
Same as Primary but:
Background: #10B981
Hover: #059669
```

### Input Fields

#### Text Input / Textarea
```
Border: 1px solid #E5E7EB
Border Radius: 8px
Padding: 12px 16px
Font: 16px Regular
Background: White

Focus State:
Border: 1px solid #4F46E5
Shadow: 0 0 0 3px rgba(79,70,229,0.1)
```

### Cards

#### Role Selection Card
```
Width: 320px (min)
Padding: 32px
Border: 2px solid #E5E7EB
Border Radius: 16px
Background: White
Shadow: 0 4px 6px rgba(0,0,0,0.05)

Hover:
Transform: translateY(-4px)
Shadow: 0 10px 15px rgba(0,0,0,0.1)
Border: 2px solid #4F46E5 (or #10B981 for patient)
```

#### Result Card
```
Padding: 24px
Border: 1px solid #E5E7EB
Border Radius: 12px
Background: White
Shadow: 0 1px 2px rgba(0,0,0,0.05)
```

#### Question Card (Patient)
```
Padding: 20px
Border: 1px solid #E5E7EB
Border Radius: 8px
Background: #F9FAFB

Hover:
Background: #D1FAE5
Border: 1px solid #10B981
Transform: translateY(-2px)
```

### Badges

#### Domain Badge
```
Padding: 6px 12px
Border Radius: 20px
Font: 14px Medium
Background: #EEF2FF
Color: #4F46E5
```

#### Source Badge
```
Padding: 4px 12px
Border Radius: 12px
Font: 12px Medium
Background: #EEF2FF
Color: #4F46E5
```

### Icons

#### Role Icons (Landing)
```
Size: 80x80px
Border Radius: 50%
Background: Linear Gradient
  Doctor: 135deg, #818CF8 0%, #4F46E5 100%
  Patient: 135deg, #34D399 0%, #10B981 100%
Icon Color: White
```

#### Result Icons
```
Size: 40x40px
Border Radius: 8px
Background: Same as role icons
Icon: 20px emoji or icon
```

### Navigation

#### Navbar
```
Height: 73px
Padding: 16px 32px
Background: White
Border Bottom: 1px solid #E5E7EB
Shadow: 0 1px 2px rgba(0,0,0,0.05)
```

#### Sidebar
```
Width: 280px
Background: White
Border Right: 1px solid #E5E7EB
Padding: 32px 16px
```

#### Domain Button
```
Padding: 12px 16px
Border Radius: 8px
Font: 15px Regular
Background: Transparent

Hover:
Background: #F9FAFB

Active:
Background: #EEF2FF
Color: #4F46E5
Font Weight: Medium
```

---

## 🎭 Page Layouts

### 1. Landing Page

**Structure:**
```
┌─────────────────────────────────────────┐
│           Logo + Tagline                 │
│         (Center aligned)                 │
├─────────────────────────────────────────┤
│                                          │
│      Select Your Role (H2)              │
│                                          │
│   ┌──────────┐    ┌──────────┐         │
│   │  Doctor  │    │ Patient  │         │
│   │   Card   │    │   Card   │         │
│   └──────────┘    └──────────┘         │
│                                          │
└─────────────────────────────────────────┘
```

**Components:**
- Logo: 40px circle + text
- Tagline: 20px secondary text
- Role cards: 320px min-width, grid auto-fit
- Spacing: 64px between sections

### 2. Doctor Dashboard

**Structure:**
```
┌─────────────────────────────────────────┐
│            Navbar (73px)                 │
├──────┬──────────────────────────────────┤
│      │                                   │
│ Side │    Query Section                 │
│ bar  │    ┌──────────────────────┐     │
│ 280  │    │  Domain Badge        │     │
│ px   │    ├──────────────────────┤     │
│      │    │  Query Input Box     │     │
│ - Do │    │  (Textarea + Button) │     │
│ main │    └──────────────────────┘     │
│ s    │                                   │
│      │    Results                       │
│ - Qu │    ┌──────────────────────┐     │
│ ick  │    │  Result Card         │     │
│ Link │    │  - Icon + Title      │     │
│ s    │    │  - Answer            │     │
│      │    │  - Sources           │     │
│      │    └──────────────────────┘     │
└──────┴──────────────────────────────────┘
```

**Key Elements:**
- Sidebar: Fixed 280px, scrollable
- Content: Max 900px, centered
- Query box: Full width, 4 rows textarea
- Results: Stacked cards with 24px gap

### 3. Patient Portal

**Structure:**
```
┌─────────────────────────────────────────┐
│    Navbar (Patient Green theme)         │
├─────────────────────────────────────────┤
│                                          │
│     How can we help you today?          │
│     (H1 + Disclaimer)                   │
│                                          │
│  ┌────────────────────────────────────┐│
│  │   Quick Questions                  ││
│  │  ┌────┐ ┌────┐ ┌────┐ ┌────┐    ││
│  │  │ Q1 │ │ Q2 │ │ Q3 │ │ Q4 │    ││
│  │  └────┘ └────┘ └────┘ └────┘    ││
│  └────────────────────────────────────┘│
│                                          │
│  ┌────────────────────────────────────┐│
│  │   Ask Your Question                ││
│  │   [Input Box]                      ││
│  │   [Get Answer Button]              ││
│  └────────────────────────────────────┘│
│                                          │
│       Results (when shown)              │
│                                          │
└─────────────────────────────────────────┘
```

**Key Elements:**
- Container: Max 900px centered
- Question cards: Grid 4 columns, responsive
- Disclaimer: Amber background warning
- Green accent throughout

---

## 🎬 Interactions & Animations

### Button Hover
```
Duration: 200ms
Easing: ease
Transform: None
Background: Color shift
```

### Card Hover
```
Duration: 300ms
Easing: ease
Transform: translateY(-4px)
Shadow: Increase elevation
```

### Page Transition
```
Duration: 300ms
Easing: ease-in-out
Effect: Fade in/out
```

### Input Focus
```
Duration: 150ms
Easing: ease
Border: Color change
Shadow: Ring appearance (3px)
```

### Loading Spinner
```
Size: 40px
Border: 3px
Animation: Spin (1s linear infinite)
```

---

## 📱 Responsive Behavior

### Mobile (< 768px)
- Stack sidebar below navbar
- Single column layout
- Role cards: 100% width
- Question cards: 2 columns
- Reduce padding: 16px
- Font sizes: Scale down 10%

### Tablet (768-1024px)
- Maintain two-column layouts
- Sidebar: Toggle/overlay option
- Question cards: 3 columns
- Moderate padding: 24px

### Desktop (> 1024px)
- Full layout as specified
- Fixed sidebar
- Maximum widths enforced
- Full padding: 32px

---

## 🛡️ Accessibility Guidelines

### Color Contrast
- Text on background: Min 4.5:1
- Large text on background: Min 3:1
- Interactive elements: Min 3:1

### Focus States
- All interactive elements must have visible focus
- Focus ring: 3px solid, 0.1 opacity of primary color
- Focus order: Logical tab sequence

### Touch Targets
- Minimum size: 44x44px
- Spacing between: 8px minimum

### Labels
- All inputs have associated labels
- Icons have aria-labels
- Buttons have descriptive text

---

## 🎯 Figma Creation Guide

### Steps to Create in Figma:

1. **Set Up File**
   - Create new file: "Aura Health - Hospital RAG"
   - Add pages: "Design System", "Landing", "Doctor", "Patient"
   - Set up 12-column grid (1200px container)

2. **Create Design System Page**
   - Color styles: Create all color variables
   - Text styles: Create all typography styles
   - Component library: Build all reusable components
     - Buttons (variants: primary, secondary, patient)
     - Inputs (states: default, focus, error)
     - Cards (variants: role, result, question)
     - Badges (variants: domain, source)

3. **Build Landing Page**
   - Frame: 1440x1024px
   - Logo component at top
   - Two role cards with auto-layout
   - Apply component variants

4. **Build Doctor Dashboard**
   - Frame: 1440x900px
   - Navbar component
   - Sidebar: Domain buttons as component set
   - Content area: Query section + results
   - Use instances of components

5. **Build Patient Portal**
   - Frame: 1440x900px
   - Patient-themed navbar
   - Quick questions: 4-card grid
   - Query section
   - Apply green theme variants

6. **Add Interactions** (Prototype tab)
   - Landing: Cards → Navigate to respective dashboards
   - Navbar: "Switch Role" → Navigate to landing
   - Domain buttons: Change state
   - Question cards: Trigger overlay or navigate

7. **Export Assets**
   - Icons: SVG export
   - Images: PNG 2x for retina
   - Design specs: Use Inspect panel

---

## 📦 Export Specifications

### For Development

**Icons**
- Format: SVG
- Size: 24x24px (standard), 48x48px (large)
- Stroke width: 2px
- Color: CurrentColor (for CSS control)

**Images**
- Format: PNG, WebP
- Resolution: 2x for retina
- Optimization: Compressed

**Design Tokens**
- Export as JSON
- Include: colors, spacing, typography
- Format: CSS variables compatible

---

## 🔗 Resources

### Fonts
- Inter: https://fonts.google.com/specimen/Inter

### Icons
- Heroicons: https://heroicons.com
- Lucide: https://lucide.dev
- Or use Figma icon plugins

### Images
- Medical illustrations: unDraw, Storyset
- Stock photos: Unsplash, Pexels

### Figma Plugins
- "Iconify" - Icon library
- "Content Reel" - Sample content
- "Contrast" - Accessibility checker
- "Stark" - Color contrast
- "Design Lint" - Design consistency

---

## ✅ Design Checklist

### Before Development Handoff

- [ ] All color styles defined
- [ ] All text styles defined  
- [ ] Components organized in library
- [ ] Responsive layouts specified
- [ ] Interactions prototyped
- [ ] Accessibility checked (contrast, focus)
- [ ] Assets exported
- [ ] Design tokens generated
- [ ] Documentation complete
- [ ] Developer feedback incorporated

---

## 📝 Notes

This design system is built for:
- **Scalability**: Easy to add new specialties
- **Consistency**: Reusable components
- **Accessibility**: WCAG AA compliant
- **Development**: CSS-friendly specifications
- **Maintenance**: Documented and organized

The HTML/CSS implementation provided follows these specifications exactly.
