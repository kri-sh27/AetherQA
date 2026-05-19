# from fastapi import FastAPI, BackgroundTasks, HTTPException
# from fastapi.middleware.cors import CORSMiddleware
# from fastapi.responses import JSONResponse, FileResponse
# from pydantic import BaseModel, HttpUrl, Field
# from typing import Optional
# import uuid
# from datetime import datetime

# from ..orchestration.orchestrator import AnalysisOrchestrator
# from ..models.analysis import AnalysisStatus, AnalysisDB

# app = FastAPI(title="AetherQA API", version="1.0.0")

# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=["http://localhost:3000"],
#     allow_credentials=True,
#     allow_methods=["*"],
#     allow_headers=["*"],
# )

# class AnalysisRequest(BaseModel):
#     url: HttpUrl = Field(..., description="Application URL to analyze")
#     options: Optional[dict] = Field(default={
#         "depth": 3,
#         "include_api": True,
#         "browsers": ["chromium", "firefox", "webkit"]
#     })
    
# class AnalysisResponse(BaseModel):
#     analysis_id: str
#     status: AnalysisStatus
#     created_at: datetime
    
# @app.post("/api/v1/analyze", response_model=AnalysisResponse)
# async def start_analysis(
#     request: AnalysisRequest,
#     background_tasks: BackgroundTasks
# ):
#     """Start a new application analysis"""
#     analysis_id = str(uuid.uuid4())
    
#     # Store initial analysis record
#     await AnalysisDB.create({
#         "id": analysis_id,
#         "url": str(request.url),
#         "status": AnalysisStatus.PENDING,
#         "created_at": datetime.utcnow()
#     })
    
#     # Start background analysis
#     orchestrator = AnalysisOrchestrator()
#     background_tasks.add_task(
#         orchestrator.run_analysis,
#         analysis_id,
#         request.url,
#         request.options
#     )
    
#     return AnalysisResponse(
#         analysis_id=analysis_id,
#         status=AnalysisStatus.PENDING,
#         created_at=datetime.utcnow()
#     )
    
# @app.get("/api/v1/analysis/{analysis_id}/status")
# async def get_analysis_status(analysis_id: str):
#     """Get analysis progress"""
#     return await AnalysisDB.get_status(analysis_id)
    
# @app.get("/api/v1/analysis/{analysis_id}/blueprint")
# async def get_test_blueprint(analysis_id: str):
#     """Retrieve generated test blueprint"""
#     blueprint = await AnalysisDB.get_blueprint(analysis_id)
#     if not blueprint:
#         raise HTTPException(status_code=404, detail="Blueprint not ready")
#     return blueprint
    
# @app.get("/api/v1/analysis/{analysis_id}/tests/{framework}")
# async def download_tests(analysis_id: str, framework: str):
#     """Download generated test code"""
#     if framework not in ["playwright", "selenium", "api"]:
#         raise HTTPException(status_code=400, detail="Invalid framework")
    
#     test_code = await AnalysisDB.get_test_code(analysis_id, framework)
#     return test_code



# from fastapi import FastAPI, HTTPException, BackgroundTasks
# from fastapi.middleware.cors import CORSMiddleware
# from fastapi.responses import JSONResponse, FileResponse
# from pydantic import BaseModel, HttpUrl, Field
# from typing import Optional, Dict, Any, List
# import uuid
# from datetime import datetime
# import asyncio
# import json
# from pathlib import Path

# # Create FastAPI app
# app = FastAPI(
#     title="AetherQA API",
#     description="AI-Powered QA Agent Platform",
#     version="1.0.0"
# )

# # Configure CORS
# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=["http://localhost:3000", "http://localhost:3001", "*"],
#     allow_credentials=True,
#     allow_methods=["*"],
#     allow_headers=["*"],
# )

# # Request/Response Models
# class AnalysisRequest(BaseModel):
#     url: HttpUrl
#     options: Optional[Dict[str, Any]] = Field(
#         default={
#             "depth": 3,
#             "include_api": True,
#             "browsers": ["chromium", "firefox", "webkit"]
#         }
#     )

# class AnalysisResponse(BaseModel):
#     analysis_id: str
#     status: str
#     created_at: datetime

# # In-memory storage
# analyses = {}
# test_reports = {}

# # ============ Helper Functions ============

# def detect_domain(url: str) -> str:
#     """Detect application domain from URL"""
#     url_lower = url.lower()
    
#     ecommerce_keywords = ['shop', 'store', 'product', 'cart', 'checkout', 'amazon', 'ebay', 'etsy']
#     saas_keywords = ['app', 'dashboard', 'subscription', 'pricing', 'login', 'signup']
#     social_keywords = ['facebook', 'twitter', 'instagram', 'linkedin', 'social']
#     blog_keywords = ['blog', 'news', 'article', 'post', 'wordpress']
    
#     for keyword in ecommerce_keywords:
#         if keyword in url_lower:
#             return "e-commerce"
#     for keyword in saas_keywords:
#         if keyword in url_lower:
#             return "saas"
#     for keyword in social_keywords:
#         if keyword in url_lower:
#             return "social-media"
#     for keyword in blog_keywords:
#         if keyword in url_lower:
#             return "blog"
    
#     return "generic-web-application"

# def generate_test_scenarios(domain: str, url: str) -> List[Dict]:
#     """Generate test scenarios based on domain"""
    
#     # Base scenarios that work for any website
#     base_scenarios = [
#         {
#             "id": "TC001",
#             "name": "Page Load and Accessibility",
#             "description": "Verify that the main page loads successfully",
#             "priority": "critical",
#             "type": "smoke",
#             "preconditions": ["Network available"],
#             "steps": [
#                 {"action": "navigate", "selector": url, "value": None},
#                 {"action": "wait_for", "selector": "body", "timeout": 10000},
#                 {"action": "assert", "type": "visible", "selector": "body", "value": None}
#             ],
#             "expected_results": ["Page loads within 5 seconds", "No console errors", "Page is responsive"]
#         },
#         {
#             "id": "TC002",
#             "name": "Form Input Validation",
#             "description": "Test all form fields for proper validation",
#             "priority": "high",
#             "type": "validation",
#             "preconditions": ["Form elements present on page"],
#             "steps": [
#                 {"action": "find_elements", "selector": "input, select, textarea", "value": None},
#                 {"action": "test_validation", "selector": "form", "value": None}
#             ],
#             "expected_results": ["Required fields have validation", "Email fields validate format", "Number fields validate range"]
#         },
#         {
#             "id": "TC003",
#             "name": "Button and Interactive Elements",
#             "description": "Verify all buttons and interactive elements work",
#             "priority": "high",
#             "type": "functional",
#             "preconditions": ["Interactive elements present"],
#             "steps": [
#                 {"action": "find_elements", "selector": "button, a, [role='button']", "value": None},
#                 {"action": "test_clicks", "selector": None, "value": None}
#             ],
#             "expected_results": ["All buttons are clickable", "No broken links", "Proper hover states"]
#         },
#         {
#             "id": "TC004",
#             "name": "Responsive Design Testing",
#             "description": "Test application on different screen sizes",
#             "priority": "medium",
#             "type": "compatibility",
#             "preconditions": ["Application is responsive"],
#             "steps": [
#                 {"action": "set_viewport", "selector": None, "value": {"width": 1920, "height": 1080}},
#                 {"action": "set_viewport", "selector": None, "value": {"width": 768, "height": 1024}},
#                 {"action": "set_viewport", "selector": None, "value": {"width": 375, "height": 667}}
#             ],
#             "expected_results": ["Layout adapts to desktop", "Layout adapts to tablet", "Layout adapts to mobile"]
#         },
#         {
#             "id": "TC005",
#             "name": "Network Error Handling",
#             "description": "Test application behavior during network issues",
#             "priority": "medium",
#             "type": "resilience",
#             "preconditions": ["Network can be simulated"],
#             "steps": [
#                 {"action": "simulate_offline", "selector": None, "value": None},
#                 {"action": "reconnect", "selector": None, "value": None}
#             ],
#             "expected_results": ["Graceful error messages", "Retry mechanisms work", "No data loss"]
#         }
#     ]
    
#     # Domain-specific scenarios
#     if domain == "e-commerce":
#         return base_scenarios + [
#             {
#                 "id": "TC006",
#                 "name": "Product Search and Filter",
#                 "description": "Test product search functionality",
#                 "priority": "critical",
#                 "type": "functional",
#                 "preconditions": ["Products available in catalog"],
#                 "steps": [
#                     {"action": "fill", "selector": ".search-input, #search", "value": "test product"},
#                     {"action": "click", "selector": ".search-button, button[type='submit']", "value": None},
#                     {"action": "wait_for", "selector": ".product-list, .search-results", "timeout": 5000}
#                 ],
#                 "expected_results": ["Search returns relevant results", "Filters work correctly", "Pagination works"]
#             },
#             {
#                 "id": "TC007",
#                 "name": "Add to Cart Flow",
#                 "description": "Test adding products to shopping cart",
#                 "priority": "critical",
#                 "type": "functional",
#                 "preconditions": ["Product page accessible"],
#                 "steps": [
#                     {"action": "click", "selector": ".add-to-cart, .buy-button", "value": None},
#                     {"action": "assert", "type": "text", "selector": ".cart-count, .cart-items", "value": None}
#                 ],
#                 "expected_results": ["Cart updates correctly", "Price calculations accurate", "Remove from cart works"]
#             },
#             {
#                 "id": "TC008",
#                 "name": "Checkout Process",
#                 "description": "Complete checkout workflow validation",
#                 "priority": "critical",
#                 "type": "e2e",
#                 "preconditions": ["Items in cart", "User logged in or guest checkout available"],
#                 "steps": [
#                     {"action": "click", "selector": ".checkout, .cart-checkout", "value": None},
#                     {"action": "fill", "selector": "#email", "value": "test@example.com"},
#                     {"action": "fill", "selector": "#address", "value": "123 Test St"},
#                     {"action": "fill", "selector": "#city", "value": "Test City"},
#                     {"action": "fill", "selector": "#zip", "value": "12345"},
#                     {"action": "click", "selector": "#submit-order", "value": None}
#                 ],
#                 "expected_results": ["Order confirmation received", "Email notification sent", "Order appears in history"]
#             }
#         ]
    
#     elif domain == "saas":
#         return base_scenarios + [
#             {
#                 "id": "TC006",
#                 "name": "User Authentication",
#                 "description": "Test login and registration flows",
#                 "priority": "critical",
#                 "type": "security",
#                 "preconditions": ["Authentication system active"],
#                 "steps": [
#                     {"action": "click", "selector": ".login, [href*='login']", "value": None},
#                     {"action": "fill", "selector": "#email, #username", "value": "test@example.com"},
#                     {"action": "fill", "selector": "#password", "value": "Test123!@#"},
#                     {"action": "click", "selector": "#submit, button[type='submit']", "value": None}
#                 ],
#                 "expected_results": ["Successful login redirects to dashboard", "Invalid credentials show error", "Session persists correctly"]
#             },
#             {
#                 "id": "TC007",
#                 "name": "Dashboard Functionality",
#                 "description": "Test main dashboard features",
#                 "priority": "high",
#                 "type": "functional",
#                 "preconditions": ["User logged in"],
#                 "steps": [
#                     {"action": "navigate", "selector": "/dashboard", "value": None},
#                     {"action": "verify_elements", "selector": ".widget, .card, .stat", "value": None}
#                 ],
#                 "expected_results": ["All widgets load", "Data displays correctly", "Interactive elements work"]
#             }
#         ]
    
#     elif domain == "social-media":
#         return base_scenarios + [
#             {
#                 "id": "TC006",
#                 "name": "Content Posting",
#                 "description": "Test creating and sharing content",
#                 "priority": "high",
#                 "type": "functional",
#                 "preconditions": ["User authenticated"],
#                 "steps": [
#                     {"action": "click", "selector": ".create-post, .share-button", "value": None},
#                     {"action": "fill", "selector": ".post-content, textarea", "value": "Test post content"},
#                     {"action": "click", "selector": ".submit-post, .share", "value": None}
#                 ],
#                 "expected_results": ["Post appears in feed", "Media upload works", "Delete functionality works"]
#             }
#         ]
    
#     return base_scenarios

# def generate_test_data(domain: str) -> Dict:
#     """Generate comprehensive test data"""
    
#     test_data = {
#         "valid_inputs": {
#             "email": "test@example.com",
#             "password": "SecurePass123!",
#             "name": "Test User",
#             "phone": "+1234567890",
#             "address": "123 Main Street, City, Country"
#         },
#         "invalid_inputs": {
#             "email": ["invalid", "missing@domain", "user@.com"],
#             "password": ["123", "short", "nodigits!"],
#             "phone": ["123", "invalid-phone", "12345678901234567890"]
#         },
#         "edge_cases": {
#             "max_length": "a" * 255,
#             "min_length": "",
#             "special_chars": "!@#$%^&*()_+{}[]|\\:;\"'<>,.?/~`",
#             "unicode": "你好世界 🌍 テスト 🧪",
#             "numbers": "1234567890",
#             "sql_injection": "' OR '1'='1",
#             "xss": "<script>alert('xss')</script>"
#         },
#         "boundary_values": {
#             "age": [0, 1, 17, 18, 19, 65, 66, 99, 100, 101, 1000],
#             "price": [0, 0.01, 0.99, 1, 9.99, 10, 99.99, 100, 1000, 9999.99],
#             "quantity": [0, 1, 2, 10, 99, 100, 101, 999, 1000]
#         },
#         "user_profiles": {
#             "admin": {"role": "admin", "permissions": ["read", "write", "delete"]},
#             "user": {"role": "user", "permissions": ["read"]},
#             "guest": {"role": "guest", "permissions": ["read_public"]}
#         }
#     }
    
#     if domain == "e-commerce":
#         test_data["products"] = {
#             "valid": {"name": "Test Product", "price": 29.99, "quantity": 10},
#             "invalid": {"name": "", "price": -10, "quantity": -1},
#             "edge": {"name": "P" * 255, "price": 0.01, "quantity": 999}
#         }
#         test_data["payment_methods"] = [
#             {"type": "credit_card", "number": "4111111111111111", "expiry": "12/25", "cvv": "123"},
#             {"type": "paypal", "email": "test@example.com"},
#             {"type": "crypto", "address": "0x1234567890abcdef"}
#         ]
    
#     elif domain == "saas":
#         test_data["subscription_tiers"] = {
#             "free": {"price": 0, "features": ["basic"]},
#             "pro": {"price": 29.99, "features": ["basic", "advanced"]},
#             "enterprise": {"price": 99.99, "features": ["basic", "advanced", "premium"]}
#         }
    
#     return test_data

# def generate_playwright_code(scenarios: List[Dict], url: str) -> str:
#     """Generate Playwright test code"""
    
#     code = f"""// AetherQA Generated Playwright Tests
# // Generated at: {datetime.utcnow().isoformat()}
# // Target URL: {url}

# import {{ test, expect }} from '@playwright/test';

# test.describe('AetherQA Automated Test Suite', () => {{
#   let page;
  
#   test.beforeEach(async ({{ browser }}) => {{
#     page = await browser.newPage();
#     await page.goto('{url}');
#     await page.waitForLoadState('networkidle');
#   }});
  
# """
    
#     for scenario in scenarios[:8]:  # Limit to 8 scenarios for readability
#         code += f"""
#   test('{scenario['id']}: {scenario['name']}', async () => {{
#     console.log('Running: {scenario['description']}');
    
# """
#         for step in scenario['steps']:
#             if step['action'] == 'navigate':
#                 code += f"    await page.goto('{step['selector']}');\n"
#             elif step['action'] == 'click':
#                 code += f"    await page.click('{step['selector']}');\n"
#             elif step['action'] == 'fill':
#                 code += f"    await page.fill('{step['selector']}', '{step['value']}');\n"
#             elif step['action'] == 'wait_for':
#                 code += f"    await page.waitForSelector('{step['selector']}', {{ timeout: {step.get('timeout', 5000)} }});\n"
#             elif step['action'] == 'assert' and step['type'] == 'visible':
#                 code += f"    await expect(page.locator('{step['selector']}')).toBeVisible();\n"
#             elif step['action'] == 'assert' and step['type'] == 'text':
#                 code += f"    await expect(page.locator('{step['selector']}')).toContainText('{step['value']}');\n"
        
#         code += f"""
#     console.log('✓ {scenario['id']} completed successfully');
#   }});
# """
    
#     code += """
#   test.afterEach(async () => {
#     await page.close();
#   });
# });
# """
    
#     return code

# def generate_selenium_code(scenarios: List[Dict], url: str) -> str:
#     """Generate Selenium test code"""
    
#     code = f'''# AetherQA Generated Selenium Tests
# # Generated at: {datetime.utcnow().isoformat()}
# # Target URL: {url}

# import pytest
# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
# from selenium.webdriver.common.keys import Keys

# class TestAetherQASuite:
    
#     @pytest.fixture
#     def driver(self):
#         driver = webdriver.Chrome()
#         driver.get("{url}")
#         driver.maximize_window()
#         yield driver
#         driver.quit()
    
# '''
    
#     for scenario in scenarios[:8]:
#         code += f"""
#     def test_{scenario['id'].lower()}_{scenario['name'].lower().replace(' ', '_')}(self, driver):
#         """{scenario['description']}"""
#         wait = WebDriverWait(driver, 10)
        
# """
#         for step in scenario['steps']:
#             if step['action'] == 'navigate':
#                 code += f"        driver.get('{step['selector']}')\n"
#             elif step['action'] == 'click':
#                 code += f"        wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, '{step['selector']}'))).click()\n"
#             elif step['action'] == 'fill':
#                 code += f"        driver.find_element(By.CSS_SELECTOR, '{step['selector']}').send_keys('{step['value']}')\n"
#             elif step['action'] == 'wait_for':
#                 code += f"        wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, '{step['selector']}')))\n"
        
#         code += f"""
#         print("✓ {scenario['id']} completed successfully")
# """
    
#     return code

# async def simulate_analysis(analysis_id: str, url: str):
#     """Simulate the analysis process"""
    
#     stages = [
#         (5, "Initializing analysis engine..."),
#         (10, f"Discovering URLs and routes for {url}..."),
#         (15, "Analyzing DNS records and SSL certificates..."),
#         (25, "Crawling UI structure and DOM tree..."),
#         (30, "Detecting page load performance metrics..."),
#         (40, "Analyzing forms and input validations..."),
#         (50, "Finding hidden and conditional elements..."),
#         (55, "Testing button states and interactive logic..."),
#         (60, "Intercepting network requests and API calls..."),
#         (65, "Analyzing API endpoints and responses..."),
#         (70, "Testing browser compatibility..."),
#         (75, "Checking mobile responsiveness..."),
#         (85, "Generating comprehensive test blueprint..."),
#         (90, "Creating test scenarios and data fixtures..."),
#         (95, "Generating test code for multiple frameworks..."),
#         (100, "Analysis complete! Test suite ready for download.")
#     ]
    
#     for progress, message in stages:
#         await asyncio.sleep(1.5)  # Simulate work
#         if analysis_id in analyses:
#             analyses[analysis_id]["progress"] = progress
#             analyses[analysis_id]["message"] = message
#             analyses[analysis_id]["status"] = "running" if progress < 100 else "completed"

# # ============ API Endpoints ============

# @app.get("/")
# async def root():
#     return {
#         "message": "AetherQA API is running",
#         "status": "healthy",
#         "version": "1.0.0",
#         "endpoints": [
#             "/health",
#             "/api/v1/analyze",
#             "/api/v1/analysis/{id}/status",
#             "/api/v1/analysis/{id}/blueprint",
#             "/api/v1/analysis/{id}/tests/{framework}"
#         ]
#     }

# @app.get("/health")
# async def health_check():
#     return {
#         "status": "healthy",
#         "timestamp": datetime.utcnow().isoformat(),
#         "active_analyses": len([a for a in analyses.values() if a["status"] == "running"])
#     }

# @app.post("/api/v1/analyze", response_model=AnalysisResponse)
# async def start_analysis(request: AnalysisRequest, background_tasks: BackgroundTasks):
#     """Start a new application analysis"""
#     analysis_id = str(uuid.uuid4())
    
#     analyses[analysis_id] = {
#         "id": analysis_id,
#         "url": str(request.url),
#         "status": "pending",
#         "progress": 0,
#         "message": "Initializing analysis...",
#         "created_at": datetime.utcnow(),
#         "options": request.options or {},
#         "domain": detect_domain(str(request.url))
#     }
    
#     # Start background analysis
#     background_tasks.add_task(simulate_analysis, analysis_id, str(request.url))
    
#     return AnalysisResponse(
#         analysis_id=analysis_id,
#         status="pending",
#         created_at=datetime.utcnow()
#     )

# @app.get("/api/v1/analysis/{analysis_id}/status")
# async def get_analysis_status(analysis_id: str):
#     """Get analysis progress"""
#     if analysis_id not in analyses:
#         raise HTTPException(status_code=404, detail=f"Analysis {analysis_id} not found")
    
#     analysis = analyses[analysis_id]
#     return {
#         "status": analysis["status"],
#         "progress": analysis["progress"],
#         "message": analysis["message"],
#         "domain": analysis.get("domain", "unknown"),
#         "started_at": analysis["created_at"].isoformat()
#     }

# @app.get("/api/v1/analysis/{analysis_id}/blueprint")
# async def get_test_blueprint(analysis_id: str):
#     """Retrieve generated test blueprint"""
#     if analysis_id not in analyses:
#         raise HTTPException(status_code=404, detail=f"Analysis {analysis_id} not found")
    
#     analysis = analyses[analysis_id]
#     domain = analysis.get("domain", detect_domain(analysis["url"]))
#     scenarios = generate_test_scenarios(domain, analysis["url"])
#     test_data = generate_test_data(domain)
    
#     # Calculate priorities
#     priority_counts = {
#         "critical": len([s for s in scenarios if s["priority"] == "critical"]),
#         "high": len([s for s in scenarios if s["priority"] == "high"]),
#         "medium": len([s for s in scenarios if s["priority"] == "medium"]),
#         "low": len([s for s in scenarios if s["priority"] == "low"])
#     }
    
#     return {
#         "metadata": {
#             "analysis_id": analysis_id,
#             "url": analysis["url"],
#             "domain": domain,
#             "generated_at": datetime.utcnow().isoformat(),
#             "total_scenarios": len(scenarios),
#             "estimated_execution_time": f"{len(scenarios) * 30} seconds",
#             "analysis_duration": f"{analysis['progress']}% complete"
#         },
#         "scenarios": scenarios,
#         "test_data": test_data,
#         "summary": {
#             "by_priority": priority_counts,
#             "by_type": {
#                 "smoke": len([s for s in scenarios if s.get("type") == "smoke"]),
#                 "functional": len([s for s in scenarios if s.get("type") == "functional"]),
#                 "validation": len([s for s in scenarios if s.get("type") == "validation"]),
#                 "e2e": len([s for s in scenarios if s.get("type") == "e2e"]),
#                 "security": len([s for s in scenarios if s.get("type") == "security"]),
#                 "compatibility": len([s for s in scenarios if s.get("type") == "compatibility"]),
#                 "resilience": len([s for s in scenarios if s.get("type") == "resilience"])
#             },
#             "recommended_frameworks": ["Playwright", "Selenium", "Cypress"],
#             "priority_areas": [
#                 "Authentication flows" if domain == "saas" else "Critical user journeys",
#                 "Form validations and data integrity",
#                 "API endpoint reliability",
#                 "Cross-browser compatibility"
#             ]
#         }
#     }

# @app.get("/api/v1/analysis/{analysis_id}/tests/{framework}")
# async def download_tests(analysis_id: str, framework: str):
#     """Download generated test code"""
#     if analysis_id not in analyses:
#         raise HTTPException(status_code=404, detail=f"Analysis {analysis_id} not found")
    
#     if framework not in ["playwright", "selenium", "api"]:
#         raise HTTPException(status_code=400, detail=f"Invalid framework. Choose from: playwright, selenium, api")
    
#     analysis = analyses[analysis_id]
#     domain = analysis.get("domain", detect_domain(analysis["url"]))
#     scenarios = generate_test_scenarios(domain, analysis["url"])
    
#     if framework == "playwright":
#         test_code = generate_playwright_code(scenarios, analysis["url"])
#         content_type = "application/javascript"
#         filename = f"aetherqa-{analysis_id[:8]}-playwright.spec.ts"
#     elif framework == "selenium":
#         test_code = generate_selenium_code(scenarios, analysis["url"])
#         content_type = "text/x-python"
#         filename = f"aetherqa-{analysis_id[:8]}-selenium_test.py"
#     else:  # api tests
#         test_code = generate_playwright_code(scenarios[:5], analysis["url"])  # Simplified for API
#         content_type = "application/javascript"
#         filename = f"aetherqa-{analysis_id[:8]}-api.spec.ts"
    
#     return JSONResponse(
#         content={
#             "framework": framework,
#             "filename": filename,
#             "code": test_code,
#             "instructions": {
#                 "playwright": "npm install -D @playwright/test && npx playwright install",
#                 "selenium": "pip install selenium pytest",
#                 "api": "npm install -D @playwright/test"
#             }[framework],
#             "run_command": {
#                 "playwright": "npx playwright test",
#                 "selenium": "pytest test_file.py -v",
#                 "api": "npx playwright test"
#             }[framework]
#         }
#     )

# @app.get("/api/v1/analyses")
# async def list_analyses():
#     """List all analyses"""
#     return {
#         "total": len(analyses),
#         "analyses": [
#             {
#                 "id": analysis["id"],
#                 "url": analysis["url"],
#                 "status": analysis["status"],
#                 "progress": analysis["progress"],
#                 "created_at": analysis["created_at"].isoformat()
#             }
#             for analysis in analyses.values()
#         ]
#     }

# @app.delete("/api/v1/analysis/{analysis_id}")
# async def delete_analysis(analysis_id: str):
#     """Delete an analysis"""
#     if analysis_id not in analyses:
#         raise HTTPException(status_code=404, detail="Analysis not found")
    
#     del analyses[analysis_id]
#     return {"message": f"Analysis {analysis_id} deleted successfully"}



from fastapi import FastAPI, HTTPException, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel, HttpUrl, Field
from typing import Optional, Dict, Any, List
import uuid
from datetime import datetime
import asyncio

# Create FastAPI app
app = FastAPI(
    title="AetherQA API",
    description="AI-Powered QA Agent Platform",
    version="1.0.0"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:3001", "*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Request/Response Models
class AnalysisRequest(BaseModel):
    url: HttpUrl
    options: Optional[Dict[str, Any]] = Field(
        default={
            "depth": 3,
            "include_api": True,
            "browsers": ["chromium", "firefox", "webkit"]
        }
    )

class AnalysisResponse(BaseModel):
    analysis_id: str
    status: str
    created_at: datetime

# In-memory storage
analyses = {}

# ============ Helper Functions ============

def detect_domain(url: str) -> str:
    """Detect application domain from URL"""
    url_lower = url.lower()
    
    ecommerce_keywords = ['shop', 'store', 'product', 'cart', 'checkout', 'amazon', 'ebay']
    saas_keywords = ['app', 'dashboard', 'subscription', 'pricing', 'login', 'signup']
    
    for keyword in ecommerce_keywords:
        if keyword in url_lower:
            return "e-commerce"
    for keyword in saas_keywords:
        if keyword in url_lower:
            return "saas"
    
    return "generic-web-application"

def generate_test_scenarios(domain: str, url: str) -> List[Dict]:
    """Generate test scenarios based on domain"""
    
    # Base scenarios that work for any website
    base_scenarios = [
        {
            "id": "TC001",
            "name": "Page Load and Accessibility",
            "description": "Verify that the main page loads successfully",
            "priority": "critical",
            "type": "smoke",
            "preconditions": ["Network available"],
            "steps": [
                {"action": "navigate", "selector": url, "value": None},
                {"action": "wait_for", "selector": "body", "timeout": 10000},
                {"action": "assert", "type": "visible", "selector": "body", "value": None}
            ],
            "expected_results": ["Page loads within 5 seconds", "No console errors", "Page is responsive"]
        },
        {
            "id": "TC002",
            "name": "Form Input Validation",
            "description": "Test all form fields for proper validation",
            "priority": "high",
            "type": "validation",
            "preconditions": ["Form elements present on page"],
            "steps": [
                {"action": "find_elements", "selector": "input, select, textarea", "value": None},
                {"action": "test_validation", "selector": "form", "value": None}
            ],
            "expected_results": ["Required fields have validation", "Email fields validate format", "Number fields validate range"]
        },
        {
            "id": "TC003",
            "name": "Button and Interactive Elements",
            "description": "Verify all buttons and interactive elements work",
            "priority": "high",
            "type": "functional",
            "preconditions": ["Interactive elements present"],
            "steps": [
                {"action": "find_elements", "selector": "button, a, [role='button']", "value": None},
                {"action": "test_clicks", "selector": None, "value": None}
            ],
            "expected_results": ["All buttons are clickable", "No broken links", "Proper hover states"]
        },
        {
            "id": "TC004",
            "name": "Responsive Design Testing",
            "description": "Test application on different screen sizes",
            "priority": "medium",
            "type": "compatibility",
            "preconditions": ["Application is responsive"],
            "steps": [
                {"action": "set_viewport", "selector": None, "value": {"width": 1920, "height": 1080}},
                {"action": "set_viewport", "selector": None, "value": {"width": 768, "height": 1024}},
                {"action": "set_viewport", "selector": None, "value": {"width": 375, "height": 667}}
            ],
            "expected_results": ["Layout adapts to desktop", "Layout adapts to tablet", "Layout adapts to mobile"]
        },
        {
            "id": "TC005",
            "name": "Network Error Handling",
            "description": "Test application behavior during network issues",
            "priority": "medium",
            "type": "resilience",
            "preconditions": ["Network can be simulated"],
            "steps": [
                {"action": "simulate_offline", "selector": None, "value": None},
                {"action": "reconnect", "selector": None, "value": None}
            ],
            "expected_results": ["Graceful error messages", "Retry mechanisms work", "No data loss"]
        }
    ]
    
    # Domain-specific scenarios
    if domain == "e-commerce":
        return base_scenarios + [
            {
                "id": "TC006",
                "name": "Product Search and Filter",
                "description": "Test product search functionality",
                "priority": "critical",
                "type": "functional",
                "preconditions": ["Products available in catalog"],
                "steps": [
                    {"action": "fill", "selector": ".search-input, #search", "value": "test product"},
                    {"action": "click", "selector": ".search-button, button[type='submit']", "value": None},
                    {"action": "wait_for", "selector": ".product-list, .search-results", "timeout": 5000}
                ],
                "expected_results": ["Search returns relevant results", "Filters work correctly", "Pagination works"]
            },
            {
                "id": "TC007",
                "name": "Add to Cart Flow",
                "description": "Test adding products to shopping cart",
                "priority": "critical",
                "type": "functional",
                "preconditions": ["Product page accessible"],
                "steps": [
                    {"action": "click", "selector": ".add-to-cart, .buy-button", "value": None},
                    {"action": "assert", "type": "text", "selector": ".cart-count, .cart-items", "value": None}
                ],
                "expected_results": ["Cart updates correctly", "Price calculations accurate", "Remove from cart works"]
            }
        ]
    
    elif domain == "saas":
        return base_scenarios + [
            {
                "id": "TC006",
                "name": "User Authentication",
                "description": "Test login and registration flows",
                "priority": "critical",
                "type": "security",
                "preconditions": ["Authentication system active"],
                "steps": [
                    {"action": "click", "selector": ".login, [href*='login']", "value": None},
                    {"action": "fill", "selector": "#email, #username", "value": "test@example.com"},
                    {"action": "fill", "selector": "#password", "value": "Test123!@#"},
                    {"action": "click", "selector": "#submit, button[type='submit']", "value": None}
                ],
                "expected_results": ["Successful login redirects to dashboard", "Invalid credentials show error", "Session persists correctly"]
            }
        ]
    
    return base_scenarios

def generate_test_data(domain: str) -> Dict:
    """Generate comprehensive test data"""
    
    test_data = {
        "valid_inputs": {
            "email": "test@example.com",
            "password": "SecurePass123!",
            "name": "Test User",
            "phone": "+1234567890"
        },
        "invalid_inputs": {
            "email": ["invalid", "missing@domain", "user@.com"],
            "password": ["123", "short", "nodigits!"]
        },
        "edge_cases": {
            "max_length": "a" * 255,
            "min_length": "",
            "special_chars": "!@#$%^&*()",
            "unicode": "你好世界"
        }
    }
    
    if domain == "e-commerce":
        test_data["products"] = {
            "valid": {"name": "Test Product", "price": 29.99, "quantity": 10},
            "invalid": {"name": "", "price": -10, "quantity": -1}
        }
    
    return test_data

def generate_playwright_code(scenarios: List[Dict], url: str) -> str:
    """Generate Playwright test code"""
    
    code_lines = [
        "// AetherQA Generated Playwright Tests",
        f"// Generated at: {datetime.utcnow().isoformat()}",
        f"// Target URL: {url}",
        "",
        "import { test, expect } from '@playwright/test';",
        "",
        "test.describe('AetherQA Automated Test Suite', () => {",
        "  let page;",
        "  ",
        "  test.beforeEach(async ({ browser }) => {",
        "    page = await browser.newPage();",
        "    await page.goto('" + url + "');",
        "    await page.waitForLoadState('networkidle');",
        "  });",
        "  "
    ]
    
    for scenario in scenarios[:6]:
        code_lines.append(f"  test('{scenario['id']}: {scenario['name']}', async () => {{")
        code_lines.append(f"    console.log('Running: {scenario['description']}');")
        code_lines.append("    ")
        
        for step in scenario['steps']:
            if step['action'] == 'navigate' and step['selector']:
                code_lines.append(f"    await page.goto('{step['selector']}');")
            elif step['action'] == 'click' and step['selector']:
                code_lines.append(f"    await page.click('{step['selector']}');")
            elif step['action'] == 'fill' and step['selector'] and step['value']:
                code_lines.append(f"    await page.fill('{step['selector']}', '{step['value']}');")
            elif step['action'] == 'wait_for' and step['selector']:
                timeout = step.get('timeout', 5000)
                code_lines.append(f"    await page.waitForSelector('{step['selector']}', {{ timeout: {timeout} }});")
            elif step['action'] == 'assert' and step.get('type') == 'visible' and step.get('selector'):
                code_lines.append(f"    await expect(page.locator('{step['selector']}')).toBeVisible();")
        
        code_lines.append(f"    console.log('Completed: {scenario['id']}');")
        code_lines.append("  });")
        code_lines.append("  ")
    
    code_lines.append("  test.afterEach(async () => {")
    code_lines.append("    await page.close();")
    code_lines.append("  });")
    code_lines.append("});")
    
    return "\n".join(code_lines)

def generate_selenium_code(scenarios: List[Dict], url: str) -> str:
    """Generate Selenium test code"""
    
    code_lines = [
        "# AetherQA Generated Selenium Tests",
        f"# Generated at: {datetime.utcnow().isoformat()}",
        f"# Target URL: {url}",
        "",
        "import pytest",
        "from selenium import webdriver",
        "from selenium.webdriver.common.by import By",
        "from selenium.webdriver.support.ui import WebDriverWait",
        "from selenium.webdriver.support import expected_conditions as EC",
        "",
        "class TestAetherQASuite:",
        "    ",
        "    @pytest.fixture",
        "    def driver(self):",
        "        driver = webdriver.Chrome()",
        f"        driver.get('{url}')",
        "        driver.maximize_window()",
        "        yield driver",
        "        driver.quit()",
        "    "
    ]
    
    for scenario in scenarios[:6]:
        test_name = scenario['id'].lower() + "_" + scenario['name'].lower().replace(' ', '_')
        code_lines.append(f"    def test_{test_name}(self, driver):")
        code_lines.append(f'        """{scenario["description"]}"""')
        code_lines.append("        wait = WebDriverWait(driver, 10)")
        code_lines.append("        ")
        
        for step in scenario['steps']:
            if step['action'] == 'navigate' and step['selector']:
                code_lines.append(f"        driver.get('{step['selector']}')")
            elif step['action'] == 'click' and step['selector']:
                code_lines.append(f"        wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, '{step['selector']}'))).click()")
            elif step['action'] == 'fill' and step['selector'] and step['value']:
                code_lines.append(f"        driver.find_element(By.CSS_SELECTOR, '{step['selector']}').send_keys('{step['value']}')")
        
        code_lines.append(f"        print('Completed: {scenario['id']}')")
        code_lines.append("    ")
        code_lines.append("")
    
    return "\n".join(code_lines)

async def simulate_analysis(analysis_id: str, url: str):
    """Simulate the analysis process"""
    
    stages = [
        (5, "Initializing analysis engine..."),
        (10, f"Discovering URLs and routes for {url}..."),
        (25, "Crawling UI structure and DOM tree..."),
        (40, "Analyzing forms and input validations..."),
        (55, "Testing button states and interactive logic..."),
        (70, "Generating comprehensive test blueprint..."),
        (85, "Creating test scenarios and data fixtures..."),
        (100, "Analysis complete! Test suite ready for download.")
    ]
    
    for progress, message in stages:
        await asyncio.sleep(1)
        if analysis_id in analyses:
            analyses[analysis_id]["progress"] = progress
            analyses[analysis_id]["message"] = message
            analyses[analysis_id]["status"] = "running" if progress < 100 else "completed"

# ============ API Endpoints ============

@app.get("/")
async def root():
    return {
        "message": "AetherQA API is running",
        "status": "healthy",
        "version": "1.0.0",
        "endpoints": [
            "/health",
            "/api/v1/analyze",
            "/api/v1/analysis/{id}/status",
            "/api/v1/analysis/{id}/blueprint",
            "/api/v1/analysis/{id}/tests/{framework}"
        ]
    }

@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "timestamp": datetime.utcnow().isoformat(),
        "active_analyses": len([a for a in analyses.values() if a["status"] == "running"])
    }

@app.post("/api/v1/analyze", response_model=AnalysisResponse)
async def start_analysis(request: AnalysisRequest, background_tasks: BackgroundTasks):
    """Start a new application analysis"""
    analysis_id = str(uuid.uuid4())
    
    analyses[analysis_id] = {
        "id": analysis_id,
        "url": str(request.url),
        "status": "pending",
        "progress": 0,
        "message": "Initializing analysis...",
        "created_at": datetime.utcnow(),
        "options": request.options or {},
        "domain": detect_domain(str(request.url))
    }
    
    # Start background analysis
    background_tasks.add_task(simulate_analysis, analysis_id, str(request.url))
    
    return AnalysisResponse(
        analysis_id=analysis_id,
        status="pending",
        created_at=datetime.utcnow()
    )

@app.get("/api/v1/analysis/{analysis_id}/status")
async def get_analysis_status(analysis_id: str):
    """Get analysis progress"""
    if analysis_id not in analyses:
        raise HTTPException(status_code=404, detail=f"Analysis {analysis_id} not found")
    
    analysis = analyses[analysis_id]
    return {
        "status": analysis["status"],
        "progress": analysis["progress"],
        "message": analysis["message"],
        "domain": analysis.get("domain", "unknown"),
        "started_at": analysis["created_at"].isoformat()
    }

@app.get("/api/v1/analysis/{analysis_id}/blueprint")
async def get_test_blueprint(analysis_id: str):
    """Retrieve generated test blueprint"""
    if analysis_id not in analyses:
        raise HTTPException(status_code=404, detail=f"Analysis {analysis_id} not found")
    
    analysis = analyses[analysis_id]
    domain = analysis.get("domain", detect_domain(analysis["url"]))
    scenarios = generate_test_scenarios(domain, analysis["url"])
    test_data = generate_test_data(domain)
    
    # Calculate priorities
    priority_counts = {
        "critical": len([s for s in scenarios if s["priority"] == "critical"]),
        "high": len([s for s in scenarios if s["priority"] == "high"]),
        "medium": len([s for s in scenarios if s["priority"] == "medium"])
    }
    
    return {
        "metadata": {
            "analysis_id": analysis_id,
            "url": analysis["url"],
            "domain": domain,
            "generated_at": datetime.utcnow().isoformat(),
            "total_scenarios": len(scenarios)
        },
        "scenarios": scenarios,
        "test_data": test_data,
        "summary": {
            "by_priority": priority_counts,
            "recommended_frameworks": ["Playwright", "Selenium"]
        }
    }

@app.get("/api/v1/analysis/{analysis_id}/tests/{framework}")
async def download_tests(analysis_id: str, framework: str):
    """Download generated test code"""
    if analysis_id not in analyses:
        raise HTTPException(status_code=404, detail=f"Analysis {analysis_id} not found")
    
    if framework not in ["playwright", "selenium", "api"]:
        raise HTTPException(status_code=400, detail="Invalid framework")
    
    analysis = analyses[analysis_id]
    domain = analysis.get("domain", detect_domain(analysis["url"]))
    scenarios = generate_test_scenarios(domain, analysis["url"])
    
    if framework == "playwright":
        test_code = generate_playwright_code(scenarios, analysis["url"])
    elif framework == "selenium":
        test_code = generate_selenium_code(scenarios, analysis["url"])
    else:
        test_code = generate_playwright_code(scenarios[:3], analysis["url"])
    
    return JSONResponse(content={
        "framework": framework,
        "code": test_code,
        "instructions": {
            "playwright": "npm install -D @playwright/test && npx playwright install",
            "selenium": "pip install selenium pytest",
            "api": "npm install -D @playwright/test"
        }[framework],
        "run_command": {
            "playwright": "npx playwright test",
            "selenium": "pytest test_file.py -v",
            "api": "npx playwright test"
        }[framework]
    })

@app.get("/api/v1/analyses")
async def list_analyses():
    """List all analyses"""
    return {
        "total": len(analyses),
        "analyses": [
            {
                "id": analysis["id"],
                "url": analysis["url"],
                "status": analysis["status"],
                "progress": analysis["progress"],
                "created_at": analysis["created_at"].isoformat()
            }
            for analysis in analyses.values()
        ]
    }

    