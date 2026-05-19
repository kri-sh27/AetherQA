from typing import Dict, List, Any
from dataclasses import dataclass, asdict
from enum import Enum
import json

class Priority(Enum):
    CRITICAL = "critical"
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"
    
@dataclass
class TestStep:
    action: str
    selector: str
    value: Any = None
    assertion: str = None
    
@dataclass
class TestCase:
    id: str
    name: str
    description: str
    priority: Priority
    preconditions: List[str]
    steps: List[TestStep]
    expected_results: List[str]
    tags: List[str]
    
class ScenarioGenerator:
    """Generates comprehensive test scenarios from analyzed data"""
    
    def __init__(self):
        self.scenario_templates = {
            'e-commerce': self._generate_ecommerce_scenarios,
            'saas': self._generate_saas_scenarios,
            'crm': self._generate_crm_scenarios,
            'blog': self._generate_blog_scenarios
        }
        
    async def generate_blueprint(
        self,
        url: str,
        scope: Dict,
        ui_structure: Dict,
        form_validation: Dict,
        hidden_elements: Dict,
        button_logic: Dict,
        network_behavior: Dict,
        compatibility: Dict
    ) -> Dict[str, Any]:
        """Generate complete test blueprint"""
        
        # Detect application domain
        domain = self._detect_domain(ui_structure, form_validation)
        
        # Generate domain-specific scenarios
        generator = self.scenario_templates.get(domain, self._generate_generic_scenarios)
        scenarios = await generator(
            ui_structure, form_validation, hidden_elements, button_logic
        )
        
        # Add cross-cutting concerns
        scenarios.extend(await self._generate_network_scenarios(network_behavior))
        scenarios.extend(await self._generate_compatibility_scenarios(compatibility))
        scenarios.extend(await self._generate_edge_cases(ui_structure))
        
        # Prioritize and organize
        prioritized = self._prioritize_scenarios(scenarios)
        
        return {
            'metadata': {
                'url': url,
                'domain': domain,
                'generated_at': datetime.utcnow().isoformat(),
                'total_scenarios': len(prioritized)
            },
            'scenarios': [asdict(s) for s in prioritized],
            'test_data': self._generate_test_data(ui_structure),
            'page_objects': self._generate_page_object_definitions(ui_structure)
        }
        
    async def _generate_ecommerce_scenarios(self, ui_structure, form_validation, hidden_elements, button_logic) -> List[TestCase]:
        """Generate e-commerce specific scenarios"""
        
        scenarios = []
        
        # Product browsing scenarios
        scenarios.append(TestCase(
            id="ECOMM_001",
            name="Product Listing Display",
            description="Verify product grid displays correctly",
            priority=Priority.HIGH,
            preconditions=["User on homepage"],
            steps=[
                TestStep("navigate", "/products"),
                TestStep("wait_for_selector", ".product-card", "Products loaded"),
                TestStep("assert_element_count", ".product-card", "> 0")
            ],
            expected_results=["Product grid displayed", "Each product has image, name, price"],
            tags=["smoke", "ui"]
        ))
        
        # Add to cart flow
        scenarios.append(TestCase(
            id="ECOMM_002",
            name="Add to Cart Functionality",
            description="Verify adding products to cart",
            priority=Priority.CRITICAL,
            preconditions=["Product in stock", "User logged out"],
            steps=[
                TestStep("click", ".product-card:first-child"),
                TestStep("click", "button:has-text('Add to Cart')"),
                TestStep("assert_text", ".cart-count", "1")
            ],
            expected_results=["Cart count increments", "Success message displayed", "Cart total updates"],
            tags=["functional", "critical"]
        ))
        
        # Checkout flow with validation
        if 'checkout' in ui_structure.get('forms', {}):
            scenarios.append(TestCase(
                id="ECOMM_003",
                name="Checkout Form Validation",
                description="Test all checkout validations",
                priority=Priority.CRITICAL,
                preconditions=["Items in cart", "On checkout page"],
                steps=[
                    TestStep("submit_form", "#checkout-form", {"email": "", "address": "123 Main St"}),
                    TestStep("assert_text", ".error-message", "Email is required"),
                    TestStep("fill", "#email", "invalid-email"),
                    TestStep("assert_text", ".error-message", "Valid email required")
                ],
                expected_results=["All validations trigger", "Submit disabled until valid", "Errors clear on correction"],
                tags=["validation", "negative"]
            ))
            
        return scenarios
        
    def _prioritize_scenarios(self, scenarios: List[TestCase]) -> List[TestCase]:
        """Prioritize test scenarios based on risk and impact"""
        
        # Sort by priority
        priority_order = {
            Priority.CRITICAL: 0,
            Priority.HIGH: 1,
            Priority.MEDIUM: 2,
            Priority.LOW: 3
        }
        
        return sorted(scenarios, key=lambda s: priority_order[s.priority])
        
    def _detect_domain(self, ui_structure: Dict, form_validation: Dict) -> str:
        """Detect application domain from UI patterns"""
        
        # Check for e-commerce indicators
        ecommerce_indicators = ['cart', 'product', 'checkout', 'add to cart', 'buy now']
        for indicator in ecommerce_indicators:
            if indicator in str(ui_structure).lower():
                return 'e-commerce'
                
        # Check for SaaS indicators
        saas_indicators = ['subscription', 'pricing', 'dashboard', 'workspace', 'team']
        for indicator in saas_indicators:
            if indicator in str(ui_structure).lower():
                return 'saas'
                
        # Check for form-heavy applications
        if len(form_validation.get('forms', [])) > 5:
            return 'crm'
            
        return 'generic'