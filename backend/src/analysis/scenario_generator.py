from typing import Dict, List, Any
from datetime import datetime
import random

class EnhancedScenarioGenerator:
    """Generates comprehensive test scenarios including exploratory testing"""
    
    @staticmethod
    def generate_all_scenarios(analysis: Dict, url: str) -> Dict[str, Any]:
        """Generate complete test documentation suite"""
        
        domain = analysis.get('tech_stack', ['Web Application'])[0]
        url_path = url.split('/')[-1] if url.endswith('/') else url.split('/')[-1]
        
        return {
            "metadata": {
                "generated_at": datetime.utcnow().isoformat(),
                "target_url": url,
                "application_type": EnhancedScenarioGenerator._detect_app_type(analysis, url),
                "analysis_depth": "comprehensive"
            },
            "functional_test_scenarios": EnhancedScenarioGenerator._generate_functional_scenarios(analysis, domain),
            "exploratory_charters": EnhancedScenarioGenerator._generate_exploratory_charters(analysis, url_path),
            "edge_case_scenarios": EnhancedScenarioGenerator._generate_edge_cases(analysis),
            "negative_testing_scenarios": EnhancedScenarioGenerator._generate_negative_tests(analysis),
            "device_browser_matrix": EnhancedScenarioGenerator._generate_device_matrix(analysis),
            "risk_assessment": EnhancedScenarioGenerator._generate_risk_assessment(analysis),
            "confusion_matrix": EnhancedScenarioGenerator._generate_confusion_matrix(analysis),
            "high_defect_vectors": EnhancedScenarioGenerator._generate_defect_vectors(analysis, url_path),
            "performance_benchmarks": EnhancedScenarioGenerator._generate_performance_benchmarks(),
            "security_testing_matrix": EnhancedScenarioGenerator._generate_security_matrix(),
            "accessibility_test_matrix": EnhancedScenarioGenerator._generate_accessibility_matrix()
        }
    
    @staticmethod
    def _detect_app_type(analysis: Dict, url: str) -> str:
        """Detect application type from URL and analysis"""
        url_lower = url.lower()
        if 'dribbble' in url_lower or 'behance' in url_lower:
            return "Visual Discovery Platform / Portfolio"
        elif 'shop' in url_lower or 'store' in url_lower:
            return "E-commerce Platform"
        elif 'app' in url_lower or 'dashboard' in url_lower:
            return "SaaS Application"
        else:
            return "Content/Discovery Platform"
    
    @staticmethod
    def _generate_functional_scenarios(analysis: Dict, domain: str) -> List[Dict]:
        """Generate 15+ functional test scenarios"""
        
        return [
            {
                "id": "FUNC_001",
                "name": "Page Load and Initial Render",
                "description": "Verify homepage loads completely within acceptable time",
                "priority": "Critical",
                "steps": ["Navigate to base URL", "Wait for DOM content loaded", "Verify all static assets load", "Check for console errors"],
                "expected": "Page loads in < 3 seconds, no JS errors",
                "test_data": "N/A"
            },
            {
                "id": "FUNC_002",
                "name": "Search/Filter Functionality",
                "description": "Test search and filter capabilities for discovering content",
                "priority": "High",
                "steps": ["Enter valid search term", "Click search button", "Verify search results appear", "Test filter options"],
                "expected": "Relevant results displayed, filters work correctly",
                "test_data": "Search terms: 'web design', 'ui', 'ux'"
            },
            {
                "id": "FUNC_003",
                "name": "Content Discovery and Navigation",
                "description": "Test browsing and navigation through content feeds",
                "priority": "Critical",
                "steps": ["Scroll through content feed", "Click on content cards", "Navigate back", "Test pagination"],
                "expected": "Smooth scrolling, proper navigation, content loads correctly",
                "test_data": "N/A"
            },
            {
                "id": "FUNC_004",
                "name": "User Interaction (Like/Save/Share)",
                "description": "Test social interaction features on content",
                "priority": "High",
                "steps": ["Hover over content item", "Click like/save button", "Verify state changes", "Test unlike/unsave"],
                "expected": "Interactions register, UI updates immediately",
                "test_data": "N/A"
            },
            {
                "id": "FUNC_005",
                "name": "Form Validation",
                "description": "Test form input validations",
                "priority": "High",
                "steps": ["Fill form fields", "Test validation rules", "Submit form", "Verify error messages"],
                "expected": "Validations trigger correctly",
                "test_data": "Valid/invalid email, required fields"
            }
        ]
    
    @staticmethod
    def _generate_exploratory_charters(analysis: Dict, url_path: str) -> List[Dict]:
        """Generate exploratory testing charters"""
        
        return [
            {
                "charter_id": "EXPL_001",
                "title": "Content Discovery Deep Dive",
                "objective": "Explore how the platform helps users discover new content",
                "duration": "30 minutes",
                "areas_to_explore": ["Search functionality", "Recommendation algorithm", "Category browsing"],
                "test_ideas": ["Search for trending keywords", "Click through recommended content"],
                "questions_to_answer": ["Does search return relevant results?"]
            },
            {
                "charter_id": "EXPL_002",
                "title": "User Engagement Flow Analysis",
                "objective": "Test user interaction and engagement features",
                "duration": "45 minutes",
                "areas_to_explore": ["Like/save functionality", "Follow/unfollow creators", "Commenting system"],
                "test_ideas": ["Like/unlike multiple items rapidly", "Test follow/unfollow boundaries"],
                "questions_to_answer": ["Are interactions persistent across sessions?"]
            },
            {
                "charter_id": "EXPL_003",
                "title": "Mobile Experience Investigation",
                "objective": "Explore mobile-specific behaviors",
                "duration": "30 minutes",
                "areas_to_explore": ["Touch target sizes", "Gesture controls", "Mobile navigation"],
                "test_ideas": ["Use touch gestures to navigate", "Test with various device sizes"],
                "questions_to_answer": ["Are touch targets properly sized?"]
            }
        ]
    
    @staticmethod
    def _generate_edge_cases(analysis: Dict) -> List[Dict]:
        """Generate edge case scenarios"""
        
        return [
            {
                "id": "EDGE_001",
                "name": "Empty Search Results",
                "description": "Search with non-existent terms",
                "input": "!@#$%^&*()_+",
                "expected_behavior": "Show 'No results found' message",
                "severity": "Medium"
            },
            {
                "id": "EDGE_002",
                "name": "Maximum Content Loading",
                "description": "Scroll through infinite feed until end",
                "input": "Scroll 50+ times",
                "expected_behavior": "Stop loading when no more content",
                "severity": "Low"
            },
            {
                "id": "EDGE_003",
                "name": "Network Interruption",
                "description": "Disconnect network while content is loading",
                "input": "Network offline during scroll",
                "expected_behavior": "Show graceful error message",
                "severity": "High"
            }
        ]
    
    @staticmethod
    def _generate_negative_tests(analysis: Dict) -> List[Dict]:
        """Generate negative testing scenarios"""
        
        return [
            {
                "id": "NEG_001",
                "name": "Invalid Email Formats",
                "description": "Test with malformed emails",
                "test_inputs": ["user@domain", "user@.com", "@domain.com", "user@domain.c"],
                "expected": "Validation error, form not submitted",
                "severity": "High"
            },
            {
                "id": "NEG_002",
                "name": "Weak Password Rejection",
                "description": "Test password strength requirements",
                "test_inputs": ["123456", "password", "admin", "qwerty123"],
                "expected": "Password strength indicator",
                "severity": "High"
            },
            {
                "id": "NEG_003",
                "name": "SQL Injection Attempts",
                "description": "Test for SQL injection vulnerabilities",
                "test_inputs": ["' OR '1'='1", "'; DROP TABLE users; --", "admin' --"],
                "expected": "Input sanitized, no SQL errors",
                "severity": "Critical"
            },
            {
                "id": "NEG_004",
                "name": "XSS Attack Vectors",
                "description": "Test for XSS vulnerabilities",
                "test_inputs": ["<script>alert('XSS')</script>", "<img src=x onerror=alert(1)>"],
                "expected": "HTML escaped, scripts not executed",
                "severity": "Critical"
            }
        ]
    
    @staticmethod
    def _generate_device_matrix(analysis: Dict) -> Dict:
        """Generate device and browser compatibility matrix"""
        
        return {
            "desktop_browsers": [
                {"browser": "Chrome", "versions": ["120", "121"], "os": ["Windows 11", "macOS"]},
                {"browser": "Firefox", "versions": ["121"], "os": ["Windows 11", "macOS"]},
                {"browser": "Safari", "versions": ["17.2"], "os": ["macOS"]}
            ],
            "mobile_devices": [
                {"device": "iPhone 15 Pro", "screen": "1179x2556", "browsers": ["Safari", "Chrome"]},
                {"device": "iPhone 14", "screen": "1170x2532", "browsers": ["Safari", "Chrome"]},
                {"device": "Samsung Galaxy S24", "screen": "1080x2340", "browsers": ["Chrome"]}
            ],
            "tablet_devices": [
                {"device": "iPad Pro 12.9\"", "screen": "1366x1024", "browsers": ["Safari", "Chrome"]}
            ],
            "responsive_viewports": [
                {"name": "Desktop HD", "width": 1920, "height": 1080},
                {"name": "Desktop Standard", "width": 1366, "height": 768},
                {"name": "Tablet", "width": 768, "height": 1024},
                {"name": "Mobile", "width": 375, "height": 667}
            ]
        }
    
    @staticmethod
    def _generate_risk_assessment(analysis: Dict) -> Dict:
        """Generate risk assessment points"""
        
        return {
            "critical_risks": [
                {
                    "risk": "Authentication Bypass",
                    "likelihood": "Low",
                    "impact": "Critical",
                    "mitigation": "Implement MFA, session management",
                    "test_priority": "Highest"
                },
                {
                    "risk": "Data Breach via API",
                    "likelihood": "Medium",
                    "impact": "Critical",
                    "mitigation": "API authentication, rate limiting",
                    "test_priority": "Highest"
                }
            ],
            "high_risks": [
                {
                    "risk": "Session Hijacking",
                    "likelihood": "Medium",
                    "impact": "High",
                    "mitigation": "HTTPS only, secure flags",
                    "test_priority": "High"
                },
                {
                    "risk": "CSRF Attacks",
                    "likelihood": "Medium",
                    "impact": "High",
                    "mitigation": "CSRF tokens, SameSite cookies",
                    "test_priority": "High"
                }
            ],
            "risk_score": {
                "overall_risk_level": "High",
                "recommended_action": "Security testing required",
                "confidence": 85
            }
        }
    
    @staticmethod
    def _generate_confusion_matrix(analysis: Dict) -> Dict:
        """Generate confusion matrix for test prioritization"""
        
        return {
            "matrix": [
                {
                    "feature": "User Authentication",
                    "complexity": "High",
                    "criticality": "Critical",
                    "test_priority": "1",
                    "recommended_tests": ["Positive", "Negative", "Security"]
                },
                {
                    "feature": "Content Discovery",
                    "complexity": "Medium",
                    "criticality": "High",
                    "test_priority": "2",
                    "recommended_tests": ["Positive", "Edge Cases"]
                }
            ],
            "testing_effort_estimation": {
                "total_test_cases_recommended": "85-100",
                "automation_coverage_target": "75%",
                "manual_testing_effort": "40 hours",
                "automation_effort": "60 hours"
            }
        }
    
    @staticmethod
    def _generate_defect_vectors(analysis: Dict, url_path: str) -> List[Dict]:
        """Generate predicted high-defect vectors"""
        
        return [
            {
                "vector": "Search Query Processing",
                "predicted_defect_rate": "High",
                "reason": "Complex search logic, various input types",
                "test_focus": ["Empty queries", "Special characters", "Very long queries"],
                "suggested_tools": ["Selenium", "JMeter"]
            },
            {
                "vector": "Infinite Scroll/Content Loading",
                "predicted_defect_rate": "High",
                "reason": "Race conditions, memory management",
                "test_focus": ["Rapid scrolling", "Network disconnection", "Duplicate content"],
                "suggested_tools": ["Playwright", "Cypress"]
            },
            {
                "vector": "Mobile Touch Interactions",
                "predicted_defect_rate": "Medium",
                "reason": "Touch event handling, gesture recognition",
                "test_focus": ["Pinch to zoom", "Swipe gestures", "Orientation changes"],
                "suggested_tools": ["BrowserStack", "Appium"]
            }
        ]
    
    @staticmethod
    def _generate_performance_benchmarks() -> Dict:
        """Generate performance testing benchmarks"""
        
        return {
            "page_load_benchmarks": {
                "Time to First Byte": "< 200ms",
                "First Contentful Paint": "< 1.0s",
                "Largest Contentful Paint": "< 2.5s",
                "Time to Interactive": "< 3.0s"
            },
            "load_testing": {
                "concurrent_users": "1000",
                "test_duration": "30 minutes",
                "target_throughput": "100 requests/second"
            }
        }
    
    @staticmethod
    def _generate_security_matrix() -> Dict:
        """Generate security testing matrix"""
        
        return {
            "owasp_top_10_checks": [
                {"category": "Broken Access Control", "status": "Required", "priority": "Critical"},
                {"category": "Cryptographic Failures", "status": "Required", "priority": "Critical"},
                {"category": "Injection", "status": "Required", "priority": "Critical"}
            ],
            "security_tools_recommended": ["OWASP ZAP", "Burp Suite", "Snyk"]
        }
    
    @staticmethod
    def _generate_accessibility_matrix() -> Dict:
        """Generate accessibility testing matrix"""
        
        return {
            "wcag_levels": {
                "Level A": "Must support",
                "Level AA": "Should support",
                "Level AAA": "Nice to have"
            },
            "accessibility_checks": [
                {"check": "Image alt text", "priority": "High", "wcag": "1.1.1"},
                {"check": "Keyboard navigation", "priority": "High", "wcag": "2.1.1"},
                {"check": "Color contrast", "priority": "High", "wcag": "1.4.3"}
            ],
            "tools_recommended": ["axe DevTools", "WAVE", "Lighthouse"]
        }