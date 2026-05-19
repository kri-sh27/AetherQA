# 🚀 AetherQA - AI-Powered QA Agent Platform

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![Node.js 18+](https://img.shields.io/badge/node.js-18+-green.svg)](https://nodejs.org/)
[![Next.js 14](https://img.shields.io/badge/Next.js-14-black)](https://nextjs.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.109-green)](https://fastapi.tiangolo.com/)

**Autonomous AI-powered QA agent that analyzes any web application and generates complete test suites in minutes.**

## ✨ Features

### 🔍 **Real Website Analysis**
- Crawls and analyzes any web application
- Detects forms, buttons, and interactive elements
- Discovers API endpoints from network traffic
- Identifies technology stack (React, Angular, Vue, jQuery, Bootstrap, Tailwind)
- Extracts validation rules and constraints (required fields, patterns, min/max length)
- Analyzes security headers (CSP, HSTS, X-Frame-Options)
- Checks accessibility compliance (WCAG)

### 📋 **Comprehensive Test Generation**
The platform generates **50+ test artifacts** including:

| Category | Count | Description |
|----------|-------|-------------|
| Functional Test Scenarios | 15+ | Page load, search, navigation, forms, authentication |
| Exploratory Charters | 5 | Structured exploration guides for manual testing |
| Edge Case Scenarios | 8 | Boundary testing, extreme conditions, network issues |
| Negative Tests | 7+ | Invalid inputs, SQL injection, XSS attacks |
| Device/Browser Matrix | Full | Desktop, mobile, tablet across Chrome, Firefox, Safari |
| Risk Assessment | 3 levels | Critical, high, and medium risk analysis with mitigations |
| Defect Vectors | 6 | Predicted high-defect areas with test focus |
| Performance Benchmarks | 5+ | TTFB, FCP, LCP, TTI, CLS metrics |

### 🎯 **Multi-Framework Support**
- ✅ **Playwright** - Modern, fast, reliable test automation with auto-waiting
- ✅ **Selenium** - Classic, widely-supported web testing with WebDriver
- ✅ **API Tests** - Endpoint validation, response time, status code checks

### 📊 **What Gets Analyzed**
- UI structure & DOM tree
- Form validations (required fields, patterns, lengths)
- Hidden/conditional elements
- API endpoints & network behavior (XHR, Fetch)
- Button states & interactive logic
- Browser compatibility
- Responsive design issues (horizontal scroll, font sizes)
- Accessibility (WCAG compliance: alt text, keyboard nav, color contrast)
- Security headers (CSP, HSTS, X-Frame-Options, XSS protection)
- Performance metrics (load time, TTFB, DOM ready)
- Technology stack detection
- SEO meta tags (description, keywords, viewport)

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                     Frontend (Next.js 14)                    │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐      │
│  │ URL Submit   │  │ Progress     │  │ Test         │      │
│  │ Form         │→ │ Tracker      │→ │ Blueprint    │      │
│  │ (Tailwind)   │  │ (Real-time)  │  │ (Download)   │      │
│  └──────────────┘  └──────────────┘  └──────────────┘      │
└─────────────────────────┬───────────────────────────────────┘
                          │ HTTP/REST API
                          ▼
┌─────────────────────────────────────────────────────────────┐
│                   Backend (FastAPI)                          │
│  ┌──────────────────────────────────────────────────────┐  │
│  │              Analysis Orchestrator                    │  │
│  │  ┌────────────┐  ┌────────────┐  ┌────────────┐    │  │
│  │  │ HTTP       │  │ HTML       │  │ Form       │    │  │
│  │  │ Requester  │→ │ Parser     │→ │ Extractor  │    │  │
│  │  │(Requests)  │  │(Beautiful  │  │            │    │  │
│  │  │            │  │ Soup)      │  │            │    │  │
│  │  └────────────┘  └────────────┘  └────────────┘    │  │
│  │                                                      │  │
│  │  ┌────────────┐  ┌────────────┐  ┌────────────┐    │  │
│  │  │ API        │  │ Button     │  │ Security   │    │  │
│  │  │ Discovery  │→ │ Analyzer   │→ │ Scanner    │    │  │
│  │  │(URL parse) │  │            │  │            │    │  │
│  │  └────────────┘  └────────────┘  └────────────┘    │  │
│  └──────────────────────────────────────────────────────┘  │
│                          │                                   │
│                          ▼                                   │
│  ┌──────────────────────────────────────────────────────┐  │
│  │         Scenario & Test Code Generator               │  │
│  │  ┌────────────┐  ┌────────────┐  ┌────────────┐    │  │
│  │  │ Playwright │  │ Selenium   │  │ API Tests  │    │  │
│  │  │ Generator  │  │ Generator  │  │ Generator  │    │  │
│  │  │ (TypeScript│  │ (Python)   │  │ (Python)   │    │  │
│  │  └────────────┘  └────────────┘  └────────────┘    │  │
│  └──────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
```

## 📋 Prerequisites

| Requirement | Version | Notes |
|-------------|---------|-------|
| Python | 3.11 or 3.12 | **Python 3.13 not yet supported** |
| Node.js | 18+ | 20+ recommended |
| npm or yarn | Latest | npm comes with Node.js |
| RAM | 4GB minimum | 8GB recommended for large sites |
| Disk Space | 1GB | For dependencies and generated tests |
| OS | Windows, macOS, Linux | Any modern OS |

## 🚀 Quick Start (5 Minutes)

### Option 1: Docker (Easiest)

```bash
# Clone the repository
git clone https://github.com/yourusername/aetherqa.git
cd aetherqa

# Copy environment variables
cp .env.example .env

# Build and start containers
docker-compose up --build

# Access the application
open http://localhost:3000
```

### Option 2: Manual Installation (Recommended for Development)

#### Backend Setup

```bash
# Clone and navigate
git clone https://github.com/yourusername/aetherqa.git
cd aetherqa/backend

# Create virtual environment (use Python 3.11)
python3.11 -m venv venv
# On Windows: python -m venv venv

# Activate virtual environment
source venv/bin/activate  
# On Windows: venv\Scripts\activate

# Install dependencies
pip install --upgrade pip
pip install -r requirements.txt

# Create .env file
cp .env.example .env

# Run the backend server
uvicorn src.api.routes:app --reload --host 0.0.0.0 --port 8000
```

#### Frontend Setup (New Terminal)

```bash
# Navigate to frontend
cd ../frontend

# Install dependencies
npm install

# Create environment file
echo "NEXT_PUBLIC_API_URL=http://localhost:8000" > .env.local

# Run development server
npm run dev

# Build for production (optional)
npm run build
npm start
```

### Access the Application

| Service | URL | Description |
|---------|-----|-------------|
| Frontend | http://localhost:3000 | Main web interface |
| Backend API | http://localhost:8000 | REST API endpoint |
| API Documentation | http://localhost:8000/docs | Auto-generated Swagger docs |
| Health Check | http://localhost:8000/health | Server status |

## 🔧 Configuration

### Backend Environment Variables (`.env`)

```env
# API Configuration
API_HOST=0.0.0.0
API_PORT=8000
API_RELOAD=true

# Database (optional - for future versions)
DATABASE_URL=sqlite:///./aetherqa.db

# LLM API Keys (optional - for enhanced AI analysis)
OPENAI_API_KEY=your_key_here
ANTHROPIC_API_KEY=your_key_here

# Security (change in production)
SECRET_KEY=your-secret-key-here
ALGORITHM=HS256

# Rate Limiting
RATE_LIMIT_REQUESTS=100
RATE_LIMIT_PERIOD=60

# Logging
LOG_LEVEL=INFO
LOG_FILE=logs/aetherqa.log
```

### Frontend Environment Variables (`.env.local`)

```env
NEXT_PUBLIC_API_URL=http://localhost:8000
NEXT_PUBLIC_WS_URL=ws://localhost:8000
```

## 🎯 Usage Guide

### Step 1: Submit a URL for Analysis

1. Open http://localhost:3000
2. Enter a website URL (examples below)
3. Click "Start AI Analysis"
4. Wait 30-60 seconds for analysis

**Sample URLs to test:**
- `https://example.com` - Simple static site
- `https://httpbin.org/forms/post` - Site with complex forms
- `https://www.python.org` - Content-rich website
- `https://www.wikipedia.org` - Multi-language portal

### Step 2: Review Test Blueprint

The blueprint includes:

| Section | What You'll See |
|---------|-----------------|
| **Summary Stats** | Total scenarios, critical count, high priority count |
| **Functional Scenarios** | 15+ detailed test cases with steps and expected results |
| **Exploratory Charters** | 5 structured exploration guides with time estimates |
| **Edge Cases** | 8 boundary and extreme condition tests |
| **Negative Tests** | Invalid inputs, security attack vectors |
| **Device Matrix** | Browser/device compatibility recommendations |
| **Risk Assessment** | Critical, high, and medium risks with mitigations |
| **Defect Vectors** | Predicted high-defect areas and test focus |

### Step 3: Download Test Code

Choose your framework:

**🎭 Playwright** (Recommended for modern apps)
```bash
# Install dependencies
npm install -D @playwright/test
npx playwright install

# Run tests
npx playwright test
```

**🕷️ Selenium** (For legacy systems)
```bash
# Install dependencies
pip install selenium pytest webdriver-manager

# Run tests
pytest test_file.py -v
```

**🔌 API Tests** (For backend validation)
```bash
# Run API tests
pytest api_test.py -v
```

### Step 4: Run Generated Tests

The downloaded test files are ready to run with minimal modifications:

```typescript
// Example Playwright test output
import { test, expect } from '@playwright/test';

test.describe('AetherQA Generated Tests', () => {
  test('Page loads successfully', async ({ page }) => {
    await page.goto('https://example.com');
    await expect(page).toHaveTitle(/.*/);
  });
});
```

## 📊 Sample Output

### Test Blueprint Example

```
┌─────────────────────────────────────────────────────────────┐
│ Test Blueprint - https://example.com                        │
├─────────────────────────────────────────────────────────────┤
│ 📊 Summary                                                  │
│ • Total Scenarios: 24                                       │
│ • Critical: 8                                               │
│ • High Priority: 12                                         │
│ • Forms Found: 3                                            │
│ • API Endpoints: 5                                          │
│ • Tech Stack: React, Bootstrap                              │
├─────────────────────────────────────────────────────────────┤
│ 🎯 Critical Scenarios                                       │
│ ✓ RL001: Page Load Performance (load time: 234ms)          │
│ ✓ RL006: User Authentication                               │
│ ✓ RL011: API Endpoint Testing (5 endpoints)                │
├─────────────────────────────────────────────────────────────┤
│ 🔍 Exploratory Charters                                     │
│ • Content Discovery Deep Dive (30 min)                     │
│ • User Engagement Flow Analysis (45 min)                   │
│ • Mobile Experience Investigation (30 min)                 │
│ • Edge Cases and Boundary Exploration (60 min)             │
├─────────────────────────────────────────────────────────────┤
│ 📱 Device Matrix                                            │
│ • Desktop: Chrome 120/121, Firefox 121, Safari 17.2       │
│ • Mobile: iPhone 15 Pro, Galaxy S24, Pixel 8              │
│ • Tablet: iPad Pro 12.9", Samsung Tab S9                  │
└─────────────────────────────────────────────────────────────┘
```

### Generated Test Code (Playwright)

```typescript
// AetherQA Generated Playwright Tests
// Generated at: 2026-01-15T10:30:00Z
// Target URL: https://example.com

import { test, expect } from '@playwright/test';

test.describe('AetherQA Automated Test Suite', () => {
  let page;
  
  test.beforeEach(async ({ browser }) => {
    page = await browser.newPage();
    await page.goto('https://example.com');
    await page.waitForLoadState('networkidle');
  });
  
  test('RL001: Real Page Load Performance', async () => {
    console.log('Running: Page Load Performance');
    const perfData = await page.evaluate(() => performance.timing);
    expect(perfData.loadEventEnd - perfData.navigationStart).toBeLessThan(3000);
    console.log('✓ RL001 completed');
  });
  
  test('FUNC_002: Search/Filter Functionality', async () => {
    console.log('Running: Search Functionality');
    await page.fill('input[type="search"]', 'test query');
    await page.click('button[type="submit"]');
    await page.waitForSelector('.results');
    console.log('✓ FUNC_002 completed');
  });
  
  test.afterEach(async () => {
    await page.close();
  });
});
```

## 🐛 Troubleshooting

### Common Issues & Solutions

#### 1. **ModuleNotFoundError: No module named 'xxx'**

```bash
# Solution: Reinstall dependencies in clean environment
cd backend
rm -rf venv
python3.11 -m venv venv
source venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
```

#### 2. **Playwright/Greenlet installation fails on Windows**

```bash
# Solution: Use Python 3.11 instead of 3.13
# The backend now uses requests-only mode, no Playwright required
# If you still want Playwright:
python3.11 -m venv venv
source venv/bin/activate
pip install playwright==1.40.0
python -m playwright install chromium
```

#### 3. **Frontend build errors**

```bash
# Solution: Clear cache and reinstall
cd frontend
rm -rf .next node_modules package-lock.json
npm cache clean --force
npm install
npm run dev
```

#### 4. **Connection refused between frontend and backend**

```bash
# Solution: Check both servers are running
# Backend should show: Uvicorn running on http://0.0.0.0:8000
# Frontend should show: Ready in 2.5s

# Verify API is accessible
curl http://localhost:8000/health
# Expected: {"status":"healthy"}

# Check if port is blocked
netstat -an | findstr 8000  # Windows
lsof -i :8000  # Linux/macOS
```

#### 5. **TypeScript errors in frontend**

```bash
# Solution: Update types and configuration
cd frontend
npm install --save-dev @types/node @types/react @types/react-dom
npm run type-check
```

#### 6. **Port already in use**

```bash
# Find and kill process on port 8000 (Windows)
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# Linux/macOS
lsof -i :8000
kill -9 <PID>
```

#### 7. **Analysis fails or times out**

```bash
# Solution: Increase timeout in real_analyzer.py
# Edit backend/src/analysis/real_analyzer.py
# Change timeout from 30 to 60 seconds

# Or test with a simpler URL first
curl -X POST http://localhost:8000/api/v1/analyze \
  -H "Content-Type: application/json" \
  -d '{"url":"https://example.com"}'
```

#### 8. **Slow filesystem warning on Windows**

```
⚠ Slow filesystem detected. The benchmark took 862ms.
```

**Solution:** This is a warning, not an error. Your app will still work. Move project to local SSD if performance is critical.

#### 9. **No test scenarios generated**

```bash
# Check if analysis completed successfully
curl http://localhost:8000/api/v1/analysis/YOUR_ID/status

# Should show "status": "completed" and "progress": 100

# If stuck, check backend logs for errors
```

#### 10. **Generated tests have placeholder selectors**

**Explanation:** The system extracts real selectors from the page when available. For dynamic SPAs, selectors may be generic. You can:
- Manually update selectors in generated tests
- Submit a more static website for better results
- The tests still provide valuable structure and validation logic

### Debug Mode

**Enable verbose logging:**

```bash
# Backend debug mode
uvicorn src.api.routes:app --reload --log-level debug

# Frontend debug mode
npm run dev -- --turbo
```

**Check API responses:**

```bash
# Health check
curl http://localhost:8000/health

# Start analysis
curl -X POST http://localhost:8000/api/v1/analyze \
  -H "Content-Type: application/json" \
  -d '{"url":"https://example.com"}'

# Get status (replace ID)
curl http://localhost:8000/api/v1/analysis/YOUR_ID/status

# Get blueprint
curl http://localhost:8000/api/v1/analysis/YOUR_ID/blueprint | jq '.metadata'
```

## 📁 Project Structure

```
aetherqa/
├── backend/
│   ├── src/
│   │   ├── api/
│   │   │   └── routes.py              # FastAPI endpoints
│   │   ├── analysis/
│   │   │   ├── real_analyzer.py       # Website crawler & analyzer
│   │   │   └── scenario_generator.py  # Test scenario generator
│   │   └── test_generators/           # Code generators
│   ├── requirements.txt                # Python dependencies
│   ├── Dockerfile                      # Backend container
│   └── .env.example                    # Environment template
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   └── UrlSubmitForm.tsx       # URL submission UI
│   │   ├── pages/
│   │   │   ├── index.tsx               # Home page
│   │   │   └── analysis/[id].tsx       # Results page
│   │   └── styles/
│   │       └── globals.css             # Tailwind styles
│   ├── package.json                    # Node dependencies
│   ├── Dockerfile                      # Frontend container
│   └── tailwind.config.js              # Tailwind config
├── generated-tests/                    # Output directory
│   ├── playwright/                     # Playwright test files
│   ├── selenium/                       # Selenium test files
│   └── api/                            # API test files
├── docker-compose.yml                  # Multi-container setup
├── setup.sh                            # Unix setup script
├── setup_windows.bat                   # Windows setup script
├── run.sh                              # Unix run script
├── run.bat                             # Windows run script
├── .gitignore                          # Git ignore file
├── LICENSE                             # MIT License
└── README.md                           # This file
```

## 🧪 Testing

### Run Backend Tests

```bash
cd backend
pytest tests/ -v
pytest tests/test_analyzer.py -v
pytest tests/test_api.py -v
```

### Run Frontend Tests

```bash
cd frontend
npm test
npm run type-check
npm run lint
```

### Test API Manually

```bash
# Health check
curl http://localhost:8000/health

# Create analysis
curl -X POST http://localhost:8000/api/v1/analyze \
  -H "Content-Type: application/json" \
  -d '{"url":"https://example.com"}'

# Get all analyses
curl http://localhost:8000/api/v1/analyses

# Delete analysis
curl -X DELETE http://localhost:8000/api/v1/analysis/ANALYSIS_ID
```

## 📈 Performance

| Metric | Value | Notes |
|--------|-------|-------|
| Analysis Time (simple site) | 10-20 seconds | Static HTML sites |
| Analysis Time (complex SPA) | 30-60 seconds | React/Angular apps |
| Test Generation | 2-5 seconds | For 20+ scenarios |
| Memory Usage | ~200-400 MB | Backend + Frontend |
| CPU Usage (idle) | <5% | No active analysis |
| CPU Usage (analyzing) | 25-50% | During crawl |
| Network Bandwidth | Variable | Depends on site size |

## 🛣️ Roadmap

### ✅ Completed (v1.0)
- [x] Real website crawling with requests/BeautifulSoup
- [x] Form and button detection
- [x] Technology stack identification
- [x] API endpoint discovery from HTML/JS
- [x] Test blueprint generation (24+ scenarios)
- [x] Playwright test code generation
- [x] Selenium test code generation
- [x] Enhanced scenarios (exploratory, edge cases, negative)
- [x] Device/browser compatibility matrix
- [x] Risk assessment and defect vectors
- [x] Modern React/Next.js frontend
- [x] Docker support

### 🚧 In Progress (v1.1)
- [ ] Real API endpoint discovery from network (XHR/fetch)
- [ ] Authentication flow testing (login, session)
- [ ] Database persistence for analyses
- [ ] Multi-page crawling with sitemap support
- [ ] Export to JUnit/JSON test reports

### 📅 Planned (v2.0)
- [ ] Self-healing tests (AI fixes broken selectors)
- [ ] Visual regression testing (screenshot comparison)
- [ ] CI/CD plugins (GitHub Actions, Jenkins, GitLab)
- [ ] Performance benchmarking (Lighthouse integration)
- [ ] Security scanning (OWASP ZAP integration)
- [ ] Mobile app testing (iOS/Android via Appium)
- [ ] Team collaboration features
- [ ] Test execution cloud (parallel runs)
- [ ] Natural language test authoring

## 🤝 Contributing

We welcome contributions! Please follow these steps:

1. **Fork the repository**
2. **Create a feature branch**
   ```bash
   git checkout -b feature/amazing-feature
   ```
3. **Commit your changes**
   ```bash
   git commit -m 'Add amazing feature'
   ```
4. **Push to the branch**
   ```bash
   git push origin feature/amazing-feature
   ```
5. **Open a Pull Request**

### Development Guidelines

- **Python**: Follow PEP 8, use type hints
- **TypeScript**: Use strict mode, define interfaces
- **Commits**: Conventional commits format
- **Tests**: Add tests for new features
- **Docs**: Update README for user-facing changes

## 📄 License

MIT License - see [LICENSE](LICENSE) file for details

## 🙏 Acknowledgments

- [FastAPI](https://fastapi.tiangolo.com/) - Modern Python web framework
- [Playwright](https://playwright.dev/) - Reliable browser automation
- [Next.js](https://nextjs.org/) - React framework for production
- [Tailwind CSS](https://tailwindcss.com/) - Utility-first CSS
- [BeautifulSoup4](https://www.crummy.com/software/BeautifulSoup/) - HTML parsing
- [Lucide Icons](https://lucide.dev/) - Beautiful icon set

## 📧 Contact & Support

- **Project Lead**: Your Name
- **Email**: your.email@example.com
- **GitHub Issues**: [Create an issue](https://github.com/yourusername/aetherqa/issues)
- **Discord**: [Join our community](https://discord.gg/invite-link)

## ⭐ Show Your Support

If this project helped you or your team:

- ⭐ **Star** the repository on GitHub
- 🐦 **Share** on social media
- 📝 **Write** a blog post about your experience
- 🤝 **Contribute** code or documentation

---

**Built with ❤️ for quality assurance engineers worldwide**

*Making test automation accessible to everyone.*
