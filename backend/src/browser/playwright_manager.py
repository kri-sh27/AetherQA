from playwright.async_api import async_playwright, Browser, Page, BrowserContext
from typing import Optional, Dict, List, Any
from dataclasses import dataclass
import asyncio
from loguru import logger
import json

@dataclass
class CrawlOptions:
    max_depth: int = 3
    max_pages: int = 50
    wait_for_network: bool = True
    screenshot_on_error: bool = True
    stealth_mode: bool = True
    timeout: int = 30000
    
class PlaywrightCrawler:
    """Advanced browser crawler with stealth and anti-detection"""
    
    def __init__(self, headless: bool = True):
        self.headless = headless
        self.browser: Optional[Browser] = None
        self.context: Optional[BrowserContext] = None
        
    async def __aenter__(self):
        await self.start()
        return self
        
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        await self.close()
        
    async def start(self):
        """Initialize browser with stealth configuration"""
        self.playwright = await async_playwright().start()
        
        # Launch with stealth arguments
        self.browser = await self.playwright.chromium.launch(
            headless=self.headless,
            args=[
                '--disable-blink-features=AutomationControlled',
                '--disable-dev-shm-usage',
                '--no-sandbox',
                '--disable-setuid-sandbox',
                '--disable-web-security',
                '--disable-features=IsolateOrigins,site-per-process'
            ]
        )
        
        # Create context with realistic viewport
        self.context = await self.browser.new_context(
            viewport={'width': 1920, 'height': 1080},
            user_agent='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            locale='en-US',
            timezone_id='America/New_York',
            permissions=['geolocation'],
            geolocation={'longitude': -74.006, 'latitude': 40.7128},
            extra_http_headers={
                'Accept-Language': 'en-US,en;q=0.9',
                'Accept-Encoding': 'gzip, deflate, br'
            }
        )
        
        # Expose stealth script
        if self.headless:
            await self.context.add_init_script("""
                Object.defineProperty(navigator, 'webdriver', {get: () => undefined});
                Object.defineProperty(navigator, 'plugins', {get: () => [1, 2, 3, 4, 5]});
                window.chrome = {runtime: {}};
            """)
            
    async def crawl_page(
        self,
        url: str,
        options: CrawlOptions = CrawlOptions()
    ) -> Dict[str, Any]:
        """Crawl a single page and extract all information"""
        page = await self.context.new_page()
        
        try:
            # Setup network interception
            network_requests = []
            page.on('request', lambda request: network_requests.append({
                'url': request.url,
                'method': request.method,
                'headers': dict(request.headers),
                'post_data': request.post_data
            }))
            
            # Navigate to URL
            response = await page.goto(
                url,
                wait_until='networkidle' if options.wait_for_network else 'load',
                timeout=options.timeout
            )
            
            # Wait for dynamic content
            await page.wait_for_load_state('domcontentloaded')
            await asyncio.sleep(1)  # Allow JavaScript execution
            
            # Extract comprehensive page data
            page_data = await self._extract_page_data(page, url)
            page_data['network_requests'] = network_requests
            page_data['status_code'] = response.status if response else None
            
            # Take screenshot if enabled
            if options.screenshot_on_error or True:
                screenshot = await page.screenshot(type='png', full_page=True)
                page_data['screenshot'] = screenshot
                
            return page_data
            
        except Exception as e:
            logger.error(f"Failed to crawl {url}: {str(e)}")
            if options.screenshot_on_error:
                screenshot = await page.screenshot(type='png')
                return {'error': str(e), 'screenshot': screenshot}
            raise
        finally:
            await page.close()
            
    async def _extract_page_data(self, page: Page, url: str) -> Dict[str, Any]:
        """Extract DOM, forms, buttons, and dynamic elements"""
        
        # Execute comprehensive extraction script
        extraction_script = """
        async () => {
            const extractForms = () => {
                const forms = [];
                document.querySelectorAll('form').forEach((form, idx) => {
                    const inputs = [];
                    form.querySelectorAll('input, select, textarea, button').forEach(input => {
                        inputs.push({
                            type: input.type || input.tagName,
                            name: input.name,
                            id: input.id,
                            className: input.className,
                            value: input.value,
                            placeholder: input.placeholder,
                            required: input.required || false,
                            disabled: input.disabled || false,
                            readonly: input.readOnly || false,
                            min: input.min,
                            max: input.max,
                            pattern: input.pattern,
                            minLength: input.minLength,
                            maxLength: input.maxLength,
                            autocomplete: input.autocomplete,
                            visibility: window.getComputedStyle(input).display !== 'none' && 
                                       window.getComputedStyle(input).visibility !== 'hidden'
                        });
                    });
                    forms.push({
                        id: form.id,
                        action: form.action,
                        method: form.method,
                        inputs: inputs,
                        submitButton: form.querySelector('button[type="submit"], input[type="submit"]')
                    });
                });
                return forms;
            };
            
            const extractButtons = () => {
                const buttons = [];
                document.querySelectorAll('button, [role="button"], .btn, [onclick]').forEach(btn => {
                    buttons.push({
                        text: btn.innerText || btn.value,
                        id: btn.id,
                        className: btn.className,
                        disabled: btn.disabled || false,
                        onclick: btn.onclick ? btn.onclick.toString() : null,
                        dataAttributes: Object.keys(btn.dataset).reduce((acc, key) => {
                            acc[key] = btn.dataset[key];
                            return acc;
                        }, {})
                    });
                });
                return buttons;
            };
            
            const extractHiddenElements = () => {
                const hidden = [];
                document.querySelectorAll('[hidden], [type="hidden"], .hidden, [style*="display: none"], [style*="visibility: hidden"]').forEach(el => {
                    hidden.push({
                        tag: el.tagName,
                        id: el.id,
                        className: el.className,
                        visibility: window.getComputedStyle(el).display,
                        parent: el.parentElement?.tagName
                    });
                });
                return hidden;
            };
            
            const getDOMStructure = () => {
                const getTree = (node, depth = 0) => {
                    if (depth > 3) return { truncated: true };
                    return {
                        tag: node.tagName?.toLowerCase(),
                        id: node.id,
                        classes: node.className,
                        children: Array.from(node.children).slice(0, 20).map(child => getTree(child, depth + 1))
                    };
                };
                return getTree(document.body);
            };
            
            return {
                title: document.title,
                url: window.location.href,
                forms: extractForms(),
                buttons: extractButtons(),
                hiddenElements: extractHiddenElements(),
                domStructure: getDOMStructure(),
                metaTags: Array.from(document.querySelectorAll('meta')).map(m => ({
                    name: m.name,
                    content: m.content
                })),
                scripts: Array.from(document.querySelectorAll('script[src]')).map(s => s.src),
                stylesheets: Array.from(document.querySelectorAll('link[rel="stylesheet"]')).map(l => l.href),
                totalInputs: document.querySelectorAll('input, select, textarea').length,
                totalInteractive: document.querySelectorAll('button, a, [onclick], [role="button"]').length
            };
        }
        """
        
        page_data = await page.evaluate(extraction_script)
        page_data['url'] = url
        
        # Extract additional metrics
        page_data['performance'] = await page.evaluate("""
            () => {
                const perf = performance.getEntriesByType('navigation')[0];
                return {
                    domContentLoaded: perf.domContentLoadedEventEnd - perf.domContentLoadedEventStart,
                    loadTime: perf.loadEventEnd - perf.loadEventStart,
                    totalTime: perf.duration
                };
            }
        """)
        
        return page_data
        
    async def crawl_sitemap(self, base_url: str, max_urls: int = 100) -> List[str]:
        """Discover URLs from sitemap.xml"""
        urls = set([base_url])
        
        try:
            # Check for sitemap
            sitemap_urls = [
                f"{base_url}/sitemap.xml",
                f"{base_url}/sitemap_index.xml",
                f"{base_url}/sitemap/sitemap.xml"
            ]
            
            for sitemap_url in sitemap_urls:
                page = await self.context.new_page()
                try:
                    response = await page.goto(sitemap_url, timeout=5000)
                    if response and response.status == 200:
                        content = await page.content()
                        # Parse XML for URLs
                        import re
                        found_urls = re.findall(r'<loc>(.*?)</loc>', content)
                        urls.update(found_urls[:max_urls])
                except:
                    pass
                finally:
                    await page.close()
                    
        except Exception as e:
            logger.warning(f"Could not fetch sitemap: {str(e)}")
            
        return list(urls)[:max_urls]
        
    async def close(self):
        """Clean up browser resources"""
        if self.context:
            await self.context.close()
        if self.browser:
            await self.browser.close()
        if self.playwright:
            await self.playwright.stop()