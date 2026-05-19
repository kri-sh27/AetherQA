from typing import Dict, Any, List
from jinja2 import Template
import re

class PlaywrightCodeGenerator:
    """Generates production-ready Playwright test code"""
    
    def __init__(self):
        self.spec_template = Template("""
import { test, expect } from '@playwright/test';
import { {{ page_object_name }} } from '../page-objects/{{ page_object_file }}';

test.describe('{{ suite_name }}', () => {
  let {{ page_object_var }};
  
  test.beforeEach(async ({ page }) => {
    {{ page_object_var }} = new {{ page_object_name }}(page);
    await {{ page_object_var }}.navigate();
  });
  
  {% for test_case in test_cases %}
  test('{{ test_case.name }}', async ({ page }) => {
    // {{ test_case.description }}
    {% for step in test_case.steps %}
    // Step: {{ step.action }} on {{ step.selector }}
    {% if step.action == 'fill' %}
    await {{ page_object_var }}.fillField('{{ step.selector }}', '{{ step.value }}');
    {% elif step.action == 'click' %}
    await {{ page_object_var }}.clickElement('{{ step.selector }}');
    {% elif step.action == 'wait_for' %}
    await {{ page_object_var }}.waitForElement('{{ step.selector }}');
    {% elif step.action == 'assert_text' %}
    await expect({{ page_object_var }}.getElement('{{ step.selector }}')).toHaveText('{{ step.value }}');
    {% elif step.action == 'assert_visible' %}
    await expect({{ page_object_var }}.getElement('{{ step.selector }}')).toBeVisible();
    {% endif %}
    {% endfor %}
    
    // Assertions
    {% for assertion in test_case.assertions %}
    await expect({{ page_object_var }}.getElement('{{ assertion.selector }}')).{{ assertion.matcher }}('{{ assertion.expected }}');
    {% endfor %}
  });
  {% endfor %}
});
""")

    async def generate_test_suite(self, blueprint: Dict[str, Any]) -> Dict[str, str]:
        """Generate complete Playwright test suite"""
        
        generated_files = {}
        
        # Generate spec files per feature
        for scenario in blueprint['scenarios']:
            if scenario['priority'] in ['critical', 'high']:
                spec_content = await self._generate_spec_file(scenario, blueprint)
                generated_files[f"{scenario['id'].lower()}.spec.ts"] = spec_content
                
        # Generate page objects
        page_objects = await self._generate_page_objects(blueprint['page_objects'])
        for po_name, po_content in page_objects.items():
            generated_files[f"page-objects/{po_name}.ts"] = po_content
            
        # Generate fixtures
        fixtures = await self._generate_fixtures(blueprint['test_data'])
        generated_files["fixtures/test-data.ts"] = fixtures
        
        # Generate config
        config = self._generate_playwright_config()
        generated_files["playwright.config.ts"] = config
        
        return generated_files
        
    async def _generate_spec_file(self, scenario: Dict, blueprint: Dict) -> str:
        """Generate individual spec file from scenario"""
        
        test_cases = []
        
        # Convert scenario to test case format
        test_case = {
            'name': scenario['name'],
            'description': scenario['description'],
            'steps': scenario['steps'],
            'assertions': [
                {'selector': step.selector, 'matcher': 'toBeVisible', 'expected': ''}
                for step in scenario['steps'] if step.action == 'assert_visible'
            ]
        }
        
        return self.spec_template.render(
            suite_name=scenario['name'].replace(' ', '_'),
            page_object_name=f"{blueprint['metadata']['domain'].capitalize()}Page",
            page_object_var="page",
            test_cases=[test_case]
        )
        
    async def _generate_page_objects(self, page_object_defs: List[Dict]) -> Dict[str, str]:
        """Generate Page Object Model classes"""
        
        po_template = Template("""
import { Page, Locator } from '@playwright/test';

export class {{ class_name }} {
  readonly page: Page;
  {% for selector in selectors %}
  readonly {{ selector.name }}: Locator;
  {% endfor %}
  
  constructor(page: Page) {
    this.page = page;
    {% for selector in selectors %}
    this.{{ selector.name }} = page.locator('{{ selector.selector }}');
    {% endfor %}
  }
  
  async navigate(): Promise<void> {
    await this.page.goto('{{ url }}');
    await this.page.waitForLoadState('networkidle');
  }
  
  async fillField(fieldName: string, value: string): Promise<void> {
    const field = this.page.locator(`[name="${fieldName}"], #${fieldName}`);
    await field.fill(value);
  }
  
  async clickElement(selector: string): Promise<void> {
    const element = this.page.locator(selector);
    await element.click();
  }
  
  async waitForElement(selector: string): Promise<void> {
    await this.page.waitForSelector(selector, { state: 'visible' });
  }
  
  async getElement(selector: string): Promise<Locator> {
    return this.page.locator(selector);
  }
}
""")
        
        po_content = po_template.render(
            class_name="ApplicationPage",
            url=page_object_defs.get('base_url', '/'),
            selectors=[
                {'name': 'submitButton', 'selector': 'button[type="submit"]'},
                {'name': 'errorMessage', 'selector': '.error-message'},
                {'name': 'successMessage', 'selector': '.success-message'}
            ]
        )
        
        return {'ApplicationPage': po_content}
        
    def _generate_playwright_config(self) -> str:
        """Generate Playwright configuration"""
        
        return """
import { defineConfig, devices } from '@playwright/test';

export default defineConfig({
  testDir: './specs',
  fullyParallel: true,
  forbidOnly: !!process.env.CI,
  retries: process.env.CI ? 2 : 0,
  workers: process.env.CI ? 1 : undefined,
  reporter: [
    ['html'],
    ['json', { outputFile: 'test-results.json' }],
    ['junit', { outputFile: 'junit.xml' }]
  ],
  use: {
    baseURL: process.env.BASE_URL || 'http://localhost:3000',
    trace: 'on-first-retry',
    screenshot: 'only-on-failure',
    video: 'retain-on-failure'
  },
  projects: [
    {
      name: 'chromium',
      use: { ...devices['Desktop Chrome'] }
    },
    {
      name: 'firefox',
      use: { ...devices['Desktop Firefox'] }
    },
    {
      name: 'webkit',
      use: { ...devices['Desktop Safari'] }
    },
    {
      name: 'mobile-chrome',
      use: { ...devices['Pixel 5'] }
    },
    {
      name: 'mobile-safari',
      use: { ...devices['iPhone 12'] }
    }
  ],
  webServer: {
    command: 'npm run start',
    url: 'http://localhost:3000',
    reuseExistingServer: !process.env.CI
  }
});
"""