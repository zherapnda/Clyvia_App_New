# Clyvia - Food Safety Detection App

Clyvia is an intelligent food safety application that helps users detect food contamination through chemical analysis. The app enables users to scan food items, perform simple chemical tests, and receive detailed contamination analysis reports.

## Features

### 🔍 Food Scanning & Analysis
- **Camera-based Food Scanning**: Capture images of food items for instant analysis
- **Food Identification**: Automatic recognition of food types and ingredients
- **Safety Scoring**: Comprehensive safety assessment with detailed metrics
- **Ingredient Analysis**: Breakdown of food components and nutritional information

### 🧪 Chemical Test Integration
- **Acid-Base Reaction Tests**: Detect spoilage through chemical reactions (e.g., vinegar test for milk, lemon juice + salt for other foods)
- **Step-by-Step Test Guidance**: Interactive instructions for performing chemical tests
- **Before/After Image Comparison**: Capture and compare images before and after chemical tests
- **Test Results Analysis**: View detailed contamination analysis results with safety verdicts

### 📚 Educational Content
- **Food Safety Categories**: 
  - Clyvia Guide
  - First-Aid for food poisoning
  - Safe Storage practices
  - Spoilage Signs and chemistry
  - Clean Kitchen guidelines
  - Dining Out Safely tips

- **Interactive Lessons**: Step-by-step educational content with progress tracking
- **Daily Challenges**: Engage with food safety knowledge through daily questions
- **Myth Busters**: Learn the truth behind common food safety misconceptions

### 📊 Analytics & Tracking
- **Personal Dashboard**: Track your food safety knowledge and scan history
- **Analytics**: View detailed statistics and trends
- **Progress Tracking**: Monitor your learning journey

### 🗺️ Location Features
- **Map Integration**: Find safe dining locations and food safety information by location

## Technology Stack

### Frontend
- **Frontend Framework**: React 18 with TypeScript
- **Build Tool**: Vite
- **UI Components**: 
  - shadcn/ui
  - Radix UI primitives
  - Tailwind CSS
- **Routing**: React Router DOM
- **State Management**: TanStack Query (React Query)
- **Animations**: Framer Motion

### Backend
- **Backend Framework**: FastAPI (Python)
- **Computer Vision**: OpenCV
- **ML Model**: XGBoost (ONNX for mobile deployment)
- **Architecture**: Hybrid Edge Model with Napkin Calibration
- **Deployment**: Google Cloud Run (serverless)
- **Database**: Firebase (for optional analytics)

See [backend/README.md](backend/README.md) for detailed backend documentation.

## Project Structure

```
Clyvia_App/
├── src/                    # Frontend React application
│   ├── components/         # Reusable UI components
│   │   ├── ui/            # shadcn/ui components
│   │   ├── AppHeader.tsx
│   │   ├── BottomNav.tsx
│   │   └── NavLink.tsx
│   ├── hooks/             # Custom React hooks
│   │   ├── useCameraCapture.tsx
│   │   └── use-mobile.tsx
│   ├── lib/               # Core utilities
│   │   └── utils.ts
│   ├── pages/             # Application pages
│   │   ├── Home.tsx
│   │   ├── FoodReport.tsx
│   │   ├── IodineTest.tsx
│   │   ├── TestResults.tsx
│   │   ├── Categories.tsx
│   │   ├── CategoryDetail.tsx
│   │   ├── LessonDetail.tsx
│   │   ├── Analytics.tsx
│   │   ├── Map.tsx
│   │   ├── Profile.tsx
│   │   └── FullReport.tsx
│   └── App.tsx            # Main application component
└── backend/               # FastAPI backend (see backend/README.md)
    ├── main.py           # FastAPI application
    ├── models.py         # Pydantic models
    ├── config.py         # Configuration
    ├── requirements.txt  # Python dependencies
    └── services/         # Business logic services
        ├── calibration_service.py  # Napkin calibration
        ├── vision_service.py       # Computer vision
        └── prediction_service.py   # ML prediction
```

## Getting Started

### Prerequisites

- Node.js (v18 or higher recommended)
- npm or yarn package manager

### Installation

#### Frontend Setup

1. Clone the repository:
```bash
git clone <repository-url>
cd Clyvia_App
```

2. Install dependencies:
```bash
npm install
```

3. Start the development server:
```bash
npm run dev
```

4. Open your browser and navigate to `http://localhost:5173` (or the port shown in your terminal)

#### Backend Setup

1. Navigate to the backend directory:
```bash
cd backend
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Start the backend server:
```bash
uvicorn main:app --reload
```

The API will be available at `http://localhost:8000` with documentation at `http://localhost:8000/docs`

**Note**: The backend is set up for demo purposes. For production use, you'll need to integrate actual ML models (YOLOv8-Nano, XGBoost ONNX) as described in the backend README.

### Building for Production

```bash
npm run build
```

The production build will be created in the `dist/` directory.

### Preview Production Build

```bash
npm run preview
```

## Usage

### Scanning Food Items

1. Navigate to the Home screen
2. Tap the camera button to scan a food item
3. Review the food analysis report with ingredients and safety scores
4. Follow recommended test procedures if suggested

### Performing Chemical Tests

1. From the Food Report page, select a recommended test
2. Follow the step-by-step instructions
3. Capture an image before applying the chemical test
4. Apply the test (e.g., add vinegar to milk, lemon juice + salt to soup)
5. Capture an image after the test
6. View detailed contamination analysis results

### Understanding Test Results

Test results provide comprehensive analysis including:
- Safety scores and metrics
- Contamination indicators
- Safety verdicts (SAFE, CAUTION, or UNSAFE)
- Detailed recommendations
- Quality assessments

## Development

### Code Style

- TypeScript strict mode enabled
- ESLint for code quality
- Prettier for code formatting (if configured)

### Adding New Features

1. Create new components in `src/components/`
2. Add new pages in `src/pages/`
3. Update routing in `src/App.tsx`
4. Add utilities in `src/lib/`

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is private and proprietary.

## Support

For questions or issues, please open an issue in the repository or contact the development team.

---

**Clyvia** - Making food safety accessible through technology and science.
